import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from config.config import CHROMEDRIVER_PATH, DEFAULT_BROWSER


class DriverFactory:
    """Create and configure a WebDriver without navigating to a page."""

    @staticmethod
    def create_driver(browser=DEFAULT_BROWSER):
        browser = browser.lower()
        if browser == "chrome":
            if os.path.isfile(CHROMEDRIVER_PATH):
                driver = webdriver.Chrome(
                    service=Service(executable_path=CHROMEDRIVER_PATH)
                )
            else:
                driver = webdriver.Chrome()
        elif browser == "firefox":
            driver = webdriver.Firefox()
        elif browser == "edge":
            driver = webdriver.Edge()
        else:
            raise ValueError(f"不支持的浏览器类型：{browser}")

        driver.maximize_window()
        return driver
