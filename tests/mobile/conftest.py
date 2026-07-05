import os

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from dotenv import load_dotenv

from mobile.config.capabilities import android_capabilities

load_dotenv()


@pytest.fixture
def mobile_driver():
    server_url = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    options = UiAutomator2Options().load_capabilities(android_capabilities())
    driver = webdriver.Remote(server_url, options=options)
    yield driver
    driver.quit()
