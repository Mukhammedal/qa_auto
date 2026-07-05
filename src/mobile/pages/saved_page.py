from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException

from mobile.pages.base_mobile_page import BaseMobilePage


class SavedPage(BaseMobilePage):
    SAVED_TAB = (AppiumBy.ACCESSIBILITY_ID, "Saved")
    SAVED_ITEM_TITLE = (AppiumBy.ID, "org.wikipedia:id/page_list_item_title")

    def open_saved(self) -> None:
        self.click(self.SAVED_TAB)

    def has_saved_article(self, title_part: str) -> bool:
        try:
            elements = self.driver.find_elements(*self.SAVED_ITEM_TITLE)
            return any(title_part.lower() in element.text.lower() for element in elements)
        except TimeoutException:
            return False
