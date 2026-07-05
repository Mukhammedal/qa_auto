import allure
import pytest

from web.pages.cart_page import CartPage
from web.pages.checkout_page import CheckoutPage
from web.pages.inventory_page import InventoryPage


@pytest.mark.web
@allure.epic("SauceDemo")
@allure.feature("Checkout")
class TestCheckout:
    @allure.title("Full checkout happy path")
    def test_checkout_happy_path(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_first_item_to_cart()
        inventory_page.open_cart()

        cart_page = CartPage(logged_in_driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(logged_in_driver)
        checkout_page.fill_customer_info("Ali", "Abzhan", "050000")
        checkout_page.continue_checkout()
        checkout_page.finish_checkout()

        assert checkout_page.get_success_message() == "Thank you for your order!"

    @allure.title("Checkout with empty first name shows validation error")
    def test_checkout_without_first_name_shows_error(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_first_item_to_cart()
        inventory_page.open_cart()

        cart_page = CartPage(logged_in_driver)
        cart_page.checkout()

        checkout_page = CheckoutPage(logged_in_driver)
        checkout_page.fill_customer_info("", "Abzhan", "050000")
        checkout_page.continue_checkout()

        assert "first name is required" in checkout_page.get_error_message().lower()
