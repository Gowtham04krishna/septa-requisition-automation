from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_requisition(driver, req_no, logger):

    #logger.log(f"Opening requisition {req_no}")

    driver.get(
        f"https://epsadmin.septa.org/vendor/requisitions/view/{req_no}/"
    )

    WebDriverWait(driver,20).until(
        EC.presence_of_element_located(
            (
                By.ID,
                "ctl00_ctl00_masterMain_cntMain_ctl00_ctrlRequisitionDetails_pnlCloseTime"
            )
        )
    )

    #logger.log("Requisition opened.")