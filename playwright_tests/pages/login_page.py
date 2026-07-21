from playwright_tests.pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "/login"
    USERNAME_INPUT = "#form-username"
    PASSWORD_INPUT = "#form-password"
    SUBMIT_BUTTON = 'button[type="submit"]'
    ERROR_MESSAGE = "p.alert.alert-error"

    def open(self, base_url):
        self.page.goto(base_url + self.URL)

    def login(self, username, password):
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
