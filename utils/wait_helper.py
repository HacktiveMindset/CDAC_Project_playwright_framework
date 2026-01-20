
from playwright.sync_api import Page

class WaitHelper:
    def __init__(self, page: Page):
        self.page = page

    def wait_visible(self, locator, timeout=5000):
        self.page.wait_for_selector(locator, state="visible", timeout=timeout)

    def wait_clickable(self, locator, timeout=5000):
        self.page.wait_for_selector(locator, state="attached", timeout=timeout)
