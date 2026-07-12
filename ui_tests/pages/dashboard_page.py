from ui_tests.pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class DashboardPage(BasePage):
    AVATAR_BTN = (By.CSS_SELECTOR, ".dropdown-menu-link-icon > .avatar")
    LOGOUT_BTN = (By.CSS_SELECTOR, '#dropdown a[href^="/logout"]')

    def is_loaded(self) -> bool:
        try:
            self.find(self.AVATAR_BTN)
            return True
        except TimeoutException:
            return False

    def _open_user_menu(self):
        self.click(self.AVATAR_BTN)

    def logout(self):
        self._open_user_menu()
        self.click(self.LOGOUT_BTN)
