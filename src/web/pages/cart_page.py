from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from web.pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    CART_ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    CART_ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.cart_button")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def get_items_count(self) -> int:
        try:
            return len(self.find_all_visible(self.CART_ITEMS))
        except TimeoutException:
            return 0

    def get_first_item_name_and_price(self) -> tuple[str, str]:
        return self.find_visible(self.CART_ITEM_NAME).text, self.find_visible(self.CART_ITEM_PRICE).text

    def remove_first_item(self) -> None:
        self.click(self.REMOVE_BUTTON)

    def has_cart_badge(self) -> bool:
        return len(self.driver.find_elements(*self.CART_BADGE)) > 0

    def checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)
