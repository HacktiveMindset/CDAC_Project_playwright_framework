
from playwright.sync_api import Page
from utils.logger import get_logger

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    def navigate(self, url):
        self.logger.info(f"Navigating to {url}")
        self.page.goto(url)

    def click(self, locator):
        self.logger.info(f"Clicking: {locator}")
        self.page.click(locator)

    def enter_text(self, locator, text):
        self.logger.info(f"Typing in {locator}")
        self.page.fill(locator, text)

    def wait_for_element(self, locator, timeout=5000):
        self.logger.info(f"Waiting for {locator}")
        self.page.wait_for_selector(locator, timeout=timeout)
