from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException

from mobile.pages.base_mobile_page import BaseMobilePage


class SearchPage(BaseMobilePage):
    SEARCH_CONTAINER = (AppiumBy.ID, "org.wikipedia:id/search_container")
    SEARCH_INPUT = (AppiumBy.ID, "org.wikipedia:id/search_src_text")
    SEARCH_RESULTS = (AppiumBy.ID, "org.wikipedia:id/page_list_item_title")
    EMPTY_VIEW = (AppiumBy.ID, "org.wikipedia:id/search_empty_view")

    def search(self, query: str) -> None:
        self.click(self.SEARCH_CONTAINER)
        self.type_text(self.SEARCH_INPUT, query)

    def get_results_count(self) -> int:
        try:
            self.wait.until(lambda driver: len(driver.find_elements(*self.SEARCH_RESULTS)) > 0)
            return len(self.driver.find_elements(*self.SEARCH_RESULTS))
        except TimeoutException:
            return 0

    def open_first_result(self) -> None:
        self.find_visible(self.SEARCH_RESULTS).click()
