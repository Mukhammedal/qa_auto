from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from web.pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    INVENTORY_ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    INVENTORY_ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    INVENTORY_ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT_SELECT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def is_opened(self) -> bool:
        return self.find_visible(self.TITLE).text == "Products"

    def get_items_count(self) -> int:
        return len(self.find_all_visible(self.INVENTORY_ITEMS))

    def sort_by_price_low_to_high(self) -> None:
        Select(self.find_visible(self.SORT_SELECT)).select_by_value("lohi")

    def get_prices(self) -> list[float]:
        elements = self.find_all_visible(self.INVENTORY_ITEM_PRICES)
        return [float(element.text.replace("$", "")) for element in elements]

    def get_first_item_name_and_price(self) -> tuple[str, str]:
        name = self.find_all_visible(self.INVENTORY_ITEM_NAMES)[0].text
        price = self.find_all_visible(self.INVENTORY_ITEM_PRICES)[0].text
        return name, price

    def add_first_item_to_cart(self) -> None:
        self.driver.find_elements(By.CSS_SELECTOR, "button.btn_inventory")[0].click()

    def get_cart_count(self) -> int:
        return int(self.find_visible(self.CART_BADGE).text)

    def open_cart(self) -> None:
        self.click(self.CART_LINK)
