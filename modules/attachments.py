from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from io import StringIO
import pandas as pd
import time
import os
import shutil
import time
from pathlib import Path
from modules.folders import get_requisition_folder

def open_attachment_popup(driver, logger, line_no):
    """
    Opens the attachment popup for a line item.
    Returns True if popup opened, otherwise False.
    """

    #logger.log(f"Checking attachments for Line {line_no}...")
    try:
        btn = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f'//*[@id="admin-adminisrator-list"]/tbody/tr[{line_no}]/td[1]/a'
                )
            )
        )
        driver.execute_script("arguments[0].click();", btn)
        time.sleep(3)
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    "LineAttachments"
                )
            )
        )

        #logger.log("Attachment popup opened.")

        return True

    except Exception:
        #logger.log("No attachment.")

        return 0

def get_attachment_table(driver, logger):

    table = driver.find_element(
        By.XPATH,
        '//*[@id="LineAttachments"]/div[2]/div/table'
    )

    df = pd.read_html(StringIO(table.get_attribute("outerHTML")))[0]

    #logger.log(f"Found {len(df)} attachment(s).")

    return df

def close_attachment_popup(driver):

    driver.find_element(
        By.XPATH,
        '//*[@id="LineAttachments"]/div[3]/div/a'
    ).click()

def download_line_attachments(driver, logger, line_no, requisition_no, close_date, req_folder):
    """
    Opens the attachment popup and returns True if attachments exist.
    (We'll add actual downloading next.)
    """

    if not open_attachment_popup(driver, logger, line_no):
        return False

    df = get_attachment_table(driver, logger)

    #logger.log("Attachment List:")
    #logger.log(df.to_string(index=False))

    attachment_count = download_attachments(
        driver,
        logger,
        req_folder
    )
    return attachment_count

def download_attachments(driver, logger, req_folder):
    """
    Download every attachment from the popup and move it
    into today's requisition folder.
    """

    chrome_downloads = str(Path.home() / "Downloads")

    rows = driver.find_elements(
        By.XPATH,
        '//*[@id="LineAttachments"]/div[2]/div/table/tbody/tr'
    )
    
    attachment_count = len(rows)

    #logger.log(f"Downloading {attachment_count} attachment(s)...")

    for i in range(1, len(rows) + 1):

        link = driver.find_element(
            By.XPATH,
            f'//*[@id="LineAttachments"]/div[2]/div/table/tbody/tr[{i}]/td[1]/a'
        )

        filename = link.text.strip()

        #logger.log(f"Downloading {filename}")

        # Delete old copy if it exists
        old_file = os.path.join(chrome_downloads, filename)

        if os.path.exists(old_file):
            os.remove(old_file)

        driver.execute_script("arguments[0].click();", link)

        timeout = time.time() + 60

        time.sleep(1)

        driver.minimize_window()

        while time.time() < timeout:

            downloaded = os.path.join(chrome_downloads, filename)
            partial = downloaded + ".crdownload"

            if os.path.exists(downloaded) and not os.path.exists(partial):

               # Wait until Chrome releases the file
               for _ in range(10):

                   try:

                       destination = os.path.join(req_folder, filename)
                       if os.path.exists(destination):
                           os.remove(destination)
                       shutil.move(downloaded, destination)
                       time.sleep(2)
                       #logger.log(f"Saved -> {destination}")

                       break

                   except PermissionError:
                       time.sleep(1)

               break           

            time.sleep(1)

        else:
            logger.log(f"Failed to download {filename}")

    close_attachment_popup(driver)

    time.sleep(1)
    return attachment_count

def count_line_attachments(driver, logger, line_no):

    #logger.log(f"Checking attachments for Line {line_no}...")

    if not open_attachment_popup(driver, logger, line_no):
        return 0

    table = get_attachment_table(driver, logger)

    if table is None:
        close_attachment_popup(driver)
        return 0

    count = len(table)

    close_attachment_popup(driver)

    return count