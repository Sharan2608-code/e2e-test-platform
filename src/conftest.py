import os
import sys
import pytest
import yaml
import allure
from playwright.sync_api import sync_playwright

# Add src directory to Python path
sys.path.insert(0, os.path.dirname(__file__))


def load_config():
    """Load configuration from config.yaml"""
    config_path = os.path.join(os.path.dirname(__file__), "..", "config", "config.yaml")
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    env = config.get("env", "dev")
    return config.get(env, {})


@pytest.fixture(scope="function")
def config():
    """Fixture to provide configuration"""
    return load_config()


@pytest.fixture(scope="function")
def page():
    """Fixture to provide Playwright page"""
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    
    yield page
    
    page.close()
    context.close()
    browser.close()
    playwright.stop()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )