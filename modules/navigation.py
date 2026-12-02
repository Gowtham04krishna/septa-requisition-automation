from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import math


def open_requisition_list(driver, logger):
    """
    Open the 'View open Quotes' page and return
    the total requisitions and page count.
    """

    logger.log("Opening View Open Quotes...")

    quote_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable(
            (By.ID, "ctl00_ctl00_masterMain_cntMain_ctl00_hlUnderOpenBids")
        )
    )

    quote_button.click()

    logger.log("Opening View All...")

    view_all_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable(
            (By.ID, "ctl00_ctl00_masterMain_cntMain_ctl00_lbtnViewAll")
        )
    )

    view_all_button.click()

    count = int(
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    '//*[@id="ctl00_ctl00_masterMain_cntMain_divMain"]/div/p/strong'
                )
            )
        ).text
    )

    pages = math.ceil(count / 10)
    logger.log(f"Total Requisitions : {count}")
    logger.log(f"Total Pages        : {pages}")

    return count, pages

def return_to_list(driver, logger):

    logger.log("Returning to requisition list...")

    driver.back()

    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located(
            (
                By.ID,
                "vendor-requisition-list"
            )
        )
    )

    logger.log("Returned to requisition list.")