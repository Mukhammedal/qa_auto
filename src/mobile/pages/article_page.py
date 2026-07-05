from appium.webdriver.common.appiumby import AppiumBy

from mobile.pages.base_mobile_page import BaseMobilePage


class ArticlePage(BaseMobilePage):
    TITLE = (AppiumBy.ID, "org.wikipedia:id/view_page_title_text")
    SAVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Save")
    MORE_OPTIONS = (AppiumBy.ACCESSIBILITY_ID, "More options")

    def get_title(self) -> str:
        return self.find_visible(self.TITLE).text

    def save_article(self) -> None:
        self.click(self.SAVE_BUTTON)

    def go_back(self) -> None:
        self.driver.back()
