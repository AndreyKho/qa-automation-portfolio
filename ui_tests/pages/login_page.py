from selenium.webdriver.common.by import By
from ui_tests.pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "/login"
    USERNAME_INPUT = (By.ID, "form-username")
    PASSWORD_INPUT = (By.ID, "form-password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'button[type="submit"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, "p.alert.alert-error")

    def open(self, base_url):
        self.driver.get(base_url + self.URL)

    def login(self, username, password):
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
