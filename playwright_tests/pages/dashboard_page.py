from playwright_tests.pages.base_page import BasePage
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class DashboardPage(BasePage):
    AVATAR_BTN = ".dropdown-menu-link-icon > .avatar"
    LOGOUT_BTN = '#dropdown a[href^="/logout"]'

    def is_loaded(self) -> bool:
        try:
            self.page.locator(self.AVATAR_BTN).wait_for(timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False

    def _open_user_menu(self):
        self.click(self.AVATAR_BTN)

    def logout(self):
        self._open_user_menu()
        self.click(self.LOGOUT_BTN)
