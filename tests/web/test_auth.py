import allure
import pytest

from web.pages.inventory_page import InventoryPage
from web.pages.login_page import LoginPage


@pytest.mark.web
@allure.epic("SauceDemo")
@allure.feature("Authorization")
class TestAuthorization:
    @allure.title("Successful login with standard_user")
    def test_standard_user_login_success(self, driver, base_url):
        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login("standard_user", "secret_sauce")

        assert InventoryPage(driver).is_opened()

    @allure.title("Locked out user gets lock error")
    def test_locked_out_user_login_error(self, driver, base_url):
        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login("locked_out_user", "secret_sauce")

        assert "locked out" in login_page.get_error_message().lower()

    @allure.title("Invalid password shows error")
    def test_invalid_password_login_error(self, driver, base_url):
        login_page = LoginPage(driver)
        login_page.open(base_url)
        login_page.login("standard_user", "wrong_password")

        assert "username and password do not match" in login_page.get_error_message().lower()
