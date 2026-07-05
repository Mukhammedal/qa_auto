import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from web.pages.login_page import LoginPage

load_dotenv()


@pytest.fixture
def base_url() -> str:
    return os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com")


@pytest.fixture
def driver():
    browser = os.getenv("BROWSER", "chrome").lower()
    headless = os.getenv("HEADLESS", "false").lower() == "true"

    if browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        web_driver = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,900")
        web_driver = webdriver.Chrome(options=options)

    web_driver.implicitly_wait(0)
    yield web_driver
    web_driver.quit()


@pytest.fixture
def logged_in_driver(driver, base_url):
    login_page = LoginPage(driver)
    login_page.open(base_url)
    login_page.login("standard_user", "secret_sauce")
    return driver
