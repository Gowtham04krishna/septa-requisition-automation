from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time


def login(driver, cfg, logger):
    """
    Login to SEPTA Vendor Portal.
    """

    #logger.log("Opening SEPTA Login Page...")

    driver.get(cfg["base_url"])

    wait = WebDriverWait(driver, 10)

    #logger.log("Entering Username...")

    username_box = driver.find_element(
        By.ID,
        "ctl00_ctl00_masterMain_cntMain_ctl00_txtUsername"
    )

    for ch in cfg["username"]:
        username_box.send_keys(ch)
        time.sleep(0.15)

    #logger.log("Entering Password...")

    password_box = driver.find_element(
        By.ID,
        "ctl00_ctl00_masterMain_cntMain_ctl00_txtPassword"
    )

    for ch in cfg["password"]:
        password_box.send_keys(ch)
        time.sleep(0.15)

    #logger.log("Submitting Login...")

    login_button = driver.find_element(
        By.ID,
        "ctl00_ctl00_masterMain_cntMain_ctl00_lbtnSubmit"
    )

    login_button.click()

    time.sleep(5)

    logger.log("Logged In")

    return True