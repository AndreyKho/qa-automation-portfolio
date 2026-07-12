from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        return el

    def click(self, locator):
        logger.info(f"Click {locator}")
        btn = self.wait.until(EC.element_to_be_clickable(locator))
        btn.click()

    def type(self, locator, text):
        logger.info(f"Type {text!r} into {locator}")
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(text)

    def get_text(self, locator):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        return el.text

    @property
    def current_url(self):
        return self.driver.current_url
