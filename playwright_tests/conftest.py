import pytest
import allure
from playwright.sync_api import sync_playwright
from playwright_tests.pages.login_page import LoginPage
from config.settings import settings


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        yield b
        b.close()


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def authenticated_page(page):
    login = LoginPage(page)
    login.open(settings.kanboard_url)
    login.login(settings.kanboard_admin_user, settings.kanboard_admin_password)
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page") or item.funcargs.get("authenticated_page")
        if page:
            allure.attach(
                page.screenshot(),
                name=f"screenshot_{item.name}",
                attachment_type=allure.attachment_type.PNG,
            )
