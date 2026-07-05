import allure
import pytest

from mobile.pages.article_page import ArticlePage
from mobile.pages.onboarding_page import OnboardingPage
from mobile.pages.search_page import SearchPage
from mobile.pages.saved_page import SavedPage


@pytest.mark.mobile
@allure.epic("Wikipedia Mobile")
class TestWikipediaAndroid:
    @allure.title("App starts and main screen is visible")
    def test_app_starts_and_main_screen_visible(self, mobile_driver):
        onboarding_page = OnboardingPage(mobile_driver)
        onboarding_page.skip_if_present()
        assert onboarding_page.is_main_screen_visible()

    @allure.title("Search valid article and open it")
    def test_search_and_open_article(self, mobile_driver):
        OnboardingPage(mobile_driver).skip_if_present()
        search_page = SearchPage(mobile_driver)
        search_page.search("Almaty")
        assert search_page.get_results_count() > 0
        search_page.open_first_result()

        article_page = ArticlePage(mobile_driver)
        assert "Almaty" in article_page.get_title()
        article_page.go_back()
        assert search_page.get_results_count() > 0

    @allure.title("Empty search does not show article results")
    def test_empty_search_has_no_results(self, mobile_driver):
        OnboardingPage(mobile_driver).skip_if_present()
        search_page = SearchPage(mobile_driver)
        search_page.search("")
        assert search_page.get_results_count() == 0

    @allure.title("Save article and verify saved section")
    def test_save_article(self, mobile_driver):
        OnboardingPage(mobile_driver).skip_if_present()
        search_page = SearchPage(mobile_driver)
        search_page.search("Almaty")
        search_page.open_first_result()

        article_page = ArticlePage(mobile_driver)
        title = article_page.get_title()
        article_page.save_article()
        mobile_driver.back()
        mobile_driver.back()

        saved_page = SavedPage(mobile_driver)
        saved_page.open_saved()
        assert saved_page.has_saved_article(title)
