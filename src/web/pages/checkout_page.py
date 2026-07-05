from selenium.webdriver.common.by import By

from web.pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".complete-header")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)

    def continue_checkout(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    def finish_checkout(self) -> None:
        self.click(self.FINISH_BUTTON)

    def get_success_message(self) -> str:
        return self.find_visible(self.SUCCESS_MESSAGE).text

    def get_error_message(self) -> str:
        return self.find_visible(self.ERROR_MESSAGE).text
