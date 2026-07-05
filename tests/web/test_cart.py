import allure
import pytest

from web.pages.cart_page import CartPage
from web.pages.inventory_page import InventoryPage


@pytest.mark.web
@allure.epic("SauceDemo")
@allure.feature("Cart")
class TestCart:
    @allure.title("Add one product to cart updates badge")
    def test_add_product_updates_cart_badge(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_first_item_to_cart()
        assert inventory_page.get_cart_count() == 1

    @allure.title("Added product has correct name and price in cart")
    def test_added_product_is_displayed_in_cart(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        expected_name, expected_price = inventory_page.get_first_item_name_and_price()
        inventory_page.add_first_item_to_cart()
        inventory_page.open_cart()

        cart_page = CartPage(logged_in_driver)
        actual_name, actual_price = cart_page.get_first_item_name_and_price()
        assert actual_name == expected_name
        assert actual_price == expected_price

    @allure.title("Remove product from cart removes item and badge")
    def test_remove_product_from_cart(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.add_first_item_to_cart()
        inventory_page.open_cart()

        cart_page = CartPage(logged_in_driver)
        cart_page.remove_first_item()
        assert cart_page.get_items_count() == 0
        assert not cart_page.has_cart_badge()
