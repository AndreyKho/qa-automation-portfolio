import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from ui_tests.pages.login_page import LoginPage
from config.settings import settings


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture(autouse=True)
def clean_state(driver):
    yield
    driver.delete_all_cookies()
    driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
    driver.get(settings.kanboard_url)


@pytest.fixture(scope="function")
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    login_page.open(settings.kanboard_url)
    login_page.login(settings.kanboard_admin_user, settings.kanboard_admin_password)
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver") or item.funcargs.get(
            "authenticated_driver"
        )
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"screenshot_{item.name}",
                attachment_type=allure.attachment_type.PNG,
            )
