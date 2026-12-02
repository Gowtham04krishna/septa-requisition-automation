from io import StringIO
import pandas as pd
from selenium.webdriver.common.by import By


def get_current_page(driver, logger):

    #logger.log("Reading requisition table...")

    table = driver.find_element(
        By.XPATH,
        '//*[@id="vendor-requisition-list"]'
    )

    html = table.get_attribute("outerHTML")

    df = pd.read_html(StringIO(html))[0]

    # Normalize column names
    df.columns = (
        df.columns
          .str.replace("\xa0", " ", regex=False)
          .str.strip()
    )

    logger.log(f"Found {len(df)} requisitions on current page.")

    return df