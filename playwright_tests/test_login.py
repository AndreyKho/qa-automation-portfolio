from playwright_tests.pages.login_page import LoginPage
from playwright_tests.pages.dashboard_page import DashboardPage
from config.settings import settings
import pytest


@pytest.mark.playwright
def test_login_success(page):
    login_page = LoginPage(page)
    login_page.open(settings.kanboard_url)
    login_page.login(settings.kanboard_admin_user, settings.kanboard_admin_password)
    dashboard = DashboardPage(page)
    assert dashboard.is_loaded()
