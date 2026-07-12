import pytest
import allure
from ui_tests.pages.login_page import LoginPage
from ui_tests.pages.dashboard_page import DashboardPage
from config.settings import settings


WRONG_PASSWORD = "wrong_password"
ERROR_TEXT = "Bad username or password"


@allure.epic("Kanboard UI")
@allure.feature("Auth")
class TestAuth:
    @allure.story("Successful login")
    @pytest.mark.ui
    def test_login_success(self, driver):
        login_page = LoginPage(driver)
        login_page.open(settings.kanboard_url)
        login_page.login(settings.kanboard_admin_user, settings.kanboard_admin_password)
        dashboard = DashboardPage(driver)
        assert dashboard.is_loaded()

    @allure.story("Error text with wrong password")
    @pytest.mark.ui
    def test_login_wrong_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open(settings.kanboard_url)
        login_page.login(settings.kanboard_admin_user, WRONG_PASSWORD)
        assert login_page.get_error_message() == ERROR_TEXT

    @allure.story("Empty username stays on /login")
    @pytest.mark.ui
    def test_login_empty_username(self, driver):
        login_page = LoginPage(driver)
        login_page.open(settings.kanboard_url)
        login_page.login("", WRONG_PASSWORD)
        assert "/login" in login_page.current_url
