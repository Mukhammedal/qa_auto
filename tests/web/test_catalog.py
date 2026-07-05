import allure
import pytest

from web.pages.inventory_page import InventoryPage


@pytest.mark.web
@allure.epic("SauceDemo")
@allure.feature("Catalog")
class TestCatalog:
    @allure.title("Products list contains expected count")
    def test_products_count(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        assert inventory_page.get_items_count() == 6

    @allure.title("Sort products by price Low to High")
    def test_sort_by_price_low_to_high(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        inventory_page.sort_by_price_low_to_high()
        prices = inventory_page.get_prices()
        assert prices == sorted(prices)
