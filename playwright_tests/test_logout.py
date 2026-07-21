from playwright_tests.pages.dashboard_page import DashboardPage
import pytest


@pytest.mark.playwright
def test_logout(authenticated_page):
    dashboard = DashboardPage(authenticated_page)
    dashboard.logout()
    assert "/login" in authenticated_page.url
