from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def next_page(driver, logger):

    #logger.log("Opening next page...")

    # Wait until the requisition table exists
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located(
            (
                By.ID,
                "vendor-requisition-list"
            )
        )
    )

    # Current table
    table = driver.find_element(
        By.ID,
        "vendor-requisition-list"
    )

    # Next button
    next_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                '//*[@id="ctl00_ctl00_masterMain_cntMain_ctl00_septaPager_septaPager_next"]'
            )
        )
    )

    driver.execute_script("arguments[0].click();", next_btn)

    # Wait until old table disappears
    WebDriverWait(driver, 30).until(
        EC.staleness_of(table)
    )

    # Wait until new table appears
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located(
            (
                By.ID,
                "vendor-requisition-list"
            )
        )
    )

    # Give SEPTA a little extra time
    time.sleep(5)

    #logger.log("Next page loaded.")