
from playwright.sync_api import sync_playwright

class DriverManager:
    _instance = None

    def __init__(self):
        self.playwright = sync_playwright().start()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = DriverManager()
        return cls._instance

    def launch_browser(self, browser_name="chromium", headless=True):
        if browser_name == "chromium":
            return self.playwright.chromium.launch(headless=headless)
        elif browser_name == "firefox":
            return self.playwright.firefox.launch(headless=headless)
        else:
            return self.playwright.webkit.launch(headless=headless)

    def stop(self):
        self.playwright.stop()
