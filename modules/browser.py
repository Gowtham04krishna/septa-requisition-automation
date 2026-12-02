from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os


def create_browser(cfg, logger):
    """
    Create and return a configured Chrome browser.
    """

    download_folder = os.path.join(
        os.path.expanduser("~"),
        "Downloads"
    )

    os.makedirs(download_folder, exist_ok=True)

    prefs = {
        "download.default_directory": download_folder,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True,
        "safebrowsing.enabled": True
    }

    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_argument("--kiosk-printing")

    #logger.log("Initializing Chrome Driver...")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    driver.minimize_window()

    #logger.log("Chrome Driver Initialized")

    return driver