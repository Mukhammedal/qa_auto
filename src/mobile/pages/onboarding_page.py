from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException

from mobile.pages.base_mobile_page import BaseMobilePage


class OnboardingPage(BaseMobilePage):
    SKIP_BUTTON = (AppiumBy.ID, "org.wikipedia:id/fragment_onboarding_skip_button")
    SEARCH_CONTAINER = (AppiumBy.ID, "org.wikipedia:id/search_container")

    def skip_if_present(self) -> None:
        try:
            self.click(self.SKIP_BUTTON)
        except TimeoutException:
            pass

    def is_main_screen_visible(self) -> bool:
        return self.find_visible(self.SEARCH_CONTAINER).is_displayed()
