import pytest
import allure
from ui_tests.pages.dashboard_page import DashboardPage


@allure.epic("Kanboard UI")
@allure.feature("Auth")
class TestLogout:
    @pytest.mark.slow
    @pytest.mark.ui
    @allure.story("Logout redirects to /login")
    def test_logout(self, authenticated_driver):
        dashboard = DashboardPage(authenticated_driver)
        dashboard.logout()
        assert "/login" in authenticated_driver.current_url
