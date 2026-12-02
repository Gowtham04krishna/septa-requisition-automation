from modules.config_loader import load_config
from modules.logger import Logger
from modules.browser import create_browser
from modules.login import login
from modules.navigation import open_requisition_list, return_to_list
from modules.requisition_list import get_current_page
from modules.requisition import open_requisition
from modules.extractor import extract_close_time, extract_line_items
from modules.pagination import next_page
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from modules.attachments import download_line_attachments, count_line_attachments
from modules.pdf_printer import save_requisition_pdf
from modules.folders import get_run_folder
from modules.folders import get_run_folder, get_requisition_folder
from modules.extractor import extract_close_date, extract_close_time, extract_line_items
from datetime import datetime
import time
from modules.google_sheet import SeptaSheet, build_rows
from modules.extractor import extract_open_date, extract_close_date, extract_close_time, extract_commodity_code, extract_line_items
from modules.daily_log import DailyLog

sheet = SeptaSheet()
cfg = load_config()

logger = Logger()

run_folder = get_run_folder()

logger.log("SEPTA Downloader")
logger.log(f"Starting...")
#logger.log(run_folder)

driver = create_browser(cfg, logger)

login(driver, cfg, logger)

total_requisitions, total_pages = open_requisition_list(driver, logger)

#logger.log(f"Ready to process {total_requisitions} requisitions.")

daily_log = DailyLog()

new_requisitions = []
updated_requisitions = []

for page in range(total_pages):

    logger.log("")
    logger.log("=" * 20 + f" PAGE {page + 1}/{total_pages} " + "=" * 20)

    # Wait until requisition table is present
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located(
            (By.ID, "vendor-requisition-list")
        )
    )

    page_df = get_current_page(driver, logger)
    #page_df = page_df.head(1)

    for _, row in page_df.iterrows():

        req_no = row["Requisition Number"]

        try:

            logger.log("=" * 60)
            logger.log(f"Processing {req_no}")

            open_requisition(driver, req_no, logger)

            time.sleep(1)

            open_date = extract_open_date(driver)

            commodity_code = extract_commodity_code(driver)

            close_date = extract_close_date(driver, logger)

            close_time = extract_close_time(driver, logger)

            line_df = extract_line_items(driver, logger)

            total_attachment_count = 0

            for _, line in line_df.iterrows():

                #logger.log(f"Line {line['Line #']} | "f"Qty: {line['Quantity Needed']} | "f"Stock: {line['Stock Number'] or '-'}")

                attachment_count = count_line_attachments(
                    driver,
                    logger,
                    int(line["Line #"]),
                )

                total_attachment_count += attachment_count

                #logger.log(f"Attachments : {attachment_count}")

                time.sleep(2)


            has_attachment = total_attachment_count > 0

            existing_rows = sheet.find_requisition_rows(req_no, open_date)

            is_updated = len(existing_rows) > 0

            today_date = datetime.now().strftime("%m/%d/%Y")

            status = "New" if not is_updated else ""

            rows = build_rows(
                today_date=today_date,
                status=status,
                open_date=open_date,
                close_date=close_date,
                close_time=close_time,
                requisition_no=req_no,
                commodity_code=commodity_code,
                line_df=line_df,
                attachment_count=total_attachment_count
            )

            if is_updated:

                changed = sheet.update_requisition(
                    req_no,
                    open_date,
                    rows
                )

                if changed:
                    logger.log("UPDATED Requisition")

                    req_folder = get_requisition_folder(
                        close_date,
                        req_no,
                        has_attachment
                    )

                    updated_requisitions.append(req_no)

                    save_requisition_pdf(
                        driver,
                        logger,
                        req_no,
                        close_date,
                        req_folder
                    )

                    if has_attachment:

                        for _, line in line_df.iterrows():

                            download_line_attachments(
                                driver,
                                logger,
                                int(line["Line #"]),
                                req_no,
                                close_date,
                                req_folder
                            )
                    logger.log("Google Sheet updated.")

                else:
                    logger.log("UNCHANGED Requisition")

            else:

                logger.log("NEW Requisition")

                req_folder = get_requisition_folder(
                    close_date,
                    req_no,
                    has_attachment
                )

                new_requisitions.append(req_no)

                sheet.append_rows(rows)

                save_requisition_pdf(
                    driver,
                    logger,
                    req_no,
                    close_date,
                    req_folder
                )

                if has_attachment:

                    for _, line in line_df.iterrows():

                        download_line_attachments(
                            driver,
                            logger,
                            int(line["Line #"]),
                            req_no,
                            close_date,
                            req_folder
                        )
                logger.log("Google Sheet updated.")

            logger.log(
                f"Total Attachments : {total_attachment_count}"
            )

            return_to_list(driver, logger)

            WebDriverWait(driver, 30).until(
                EC.presence_of_element_located(
                    (By.ID, "vendor-requisition-list")
                )
            )

            time.sleep(2)
        except Exception as e:

            logger.log(f"ERROR processing {req_no}")
            logger.log(str(e))

            # Try to recover by returning to the list
            try:
                return_to_list(driver, logger)
            except:
                pass

            continue

        # Wait until requisition list comes back
        WebDriverWait(driver, 30).until(
            EC.presence_of_element_located(
                (By.ID, "vendor-requisition-list")
            )
        )

        time.sleep(2)

    # Move to next page
    if page < total_pages - 1:

        #logger.log("Current URL: " + driver.current_url)
        #logger.log("Page Title: " + driver.title)

        # Fresh debug AFTER returning to list
        #tables = driver.find_elements(By.TAG_NAME, "table")

        #logger.log(f"Found {len(tables)} tables")

        #for i, table in enumerate(tables):
            #logger.log(
                #f"Table {i + 1}: {table.get_attribute('id')}"
            #)

        time.sleep(3)

        next_page(driver, logger)

#sheet.delete_removed_requisitions()

daily_log.save(
    new_requisitions,
    updated_requisitions
)

driver.quit()

logger.log("Browser Closed")
logger.log("Processing Finished.")