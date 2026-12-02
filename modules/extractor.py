from io import StringIO
import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re
from datetime import datetime


def normalize_date(date_str):

    if not date_str:
        return ""

    try:
        date_str = str(date_str).strip().replace("-", "/")

        return datetime.strptime(
            date_str,
            "%m/%d/%Y"
        ).strftime("%m/%d/%Y")

    except Exception:
        return str(date_str).strip()

def extract_close_date(driver, logger):

    close_date = normalize_date(
        driver.find_element(
            By.ID,
            "ctl00_ctl00_masterMain_cntMain_ctl00_ctrlRequisitionDetails_pnlCloseDate"
        ).text
    )

    logger.log(f"Close Date : {close_date}")

    return close_date

def extract_close_time(driver, logger):

    #logger.log("Extracting Close Time...")

    close_time = driver.find_element(
        By.ID,
        "ctl00_ctl00_masterMain_cntMain_ctl00_ctrlRequisitionDetails_pnlCloseTime"
    ).text

    #logger.log(f"Close Time : {close_time}")

    return close_time

def extract_line_items(driver, logger):

    #logger.log("Extracting Line Items...")

    table = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located(
            (By.ID, "admin-adminisrator-list")
        )
    )

    df = pd.read_html(
        StringIO(table.get_attribute("outerHTML"))
    )[0]

    df.columns = (
        df.columns
          .str.replace("\xa0", " ", regex=False)
          .str.strip()
    )
    
    df["Stock Number"] = df["Description"].apply(extract_stock_number)

    df["Required Date"] = df["Required Date"].apply(normalize_date)

    logger.log(f" {len(df)} Line Items")

    return df

def extract_stock_number(description):

    if not isinstance(description, str):
        return ""

    match = re.search(
        r"SEPTA STOCK NO\.\s*-\s*([A-Za-z0-9\-]+)",
        description,
        re.IGNORECASE,
    )

    if match:
        return match.group(1).strip()

    return ""

def extract_open_date(driver):

    return normalize_date(
        driver.find_element(
            By.ID,
            "ctl00_ctl00_masterMain_cntMain_ctl00_ctrlRequisitionDetails_pnlOpenDate"
        ).text
    )


def extract_commodity_code(driver):

    return driver.find_element(
        By.ID,
        "ctl00_ctl00_masterMain_cntMain_ctl00_ctrlRequisitionDetails_pnlCommodityCode"
    ).text.strip()