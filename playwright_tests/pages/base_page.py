import logging
from playwright.sync_api import Page

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, url: str):
        self.page.goto(url)

    def click(self, selector: str):
        logger.info(f"Click {selector!r}")
        self.page.locator(selector).click()

    def type(self, selector: str, text: str):
        logger.info(f"Type {text!r} into {selector!r}")
        self.page.locator(selector).fill(text)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    @property
    def current_url(self):
        return self.page.url
