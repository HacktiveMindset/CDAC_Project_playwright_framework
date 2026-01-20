
import pytest
from utils.driver_manager import DriverManager
from utils.config_reader import ConfigReader

@pytest.fixture(scope="session")
def config():
    return ConfigReader.load_env("dev")

@pytest.fixture(scope="function")
def page(config):
    dm = DriverManager.get_instance()
    browser = dm.launch_browser(config["browser"], config["headless"])
    context = browser.new_context()
    page = context.new_page()
    yield page
    browser.close()
    dm.stop()
