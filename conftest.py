"""Shared fixtures and hooks: driver setup, auto-login, failure screenshots."""
import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import Settings
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils import data

SCREENSHOT_DIR = os.path.join("reports", "screenshots")


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome headless")
    parser.addoption("--base-url", default=Settings.BASE_URL, help="Site under test")


@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--base-url")


@pytest.fixture
def driver(request):
    opts = Options()
    if request.config.getoption("--headless") or os.getenv("CI"):
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--disable-notifications")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    drv = webdriver.Chrome(options=opts)  # Selenium Manager fetches the driver
    yield drv
    drv.quit()


# ---------- page-object fixtures ----------
@pytest.fixture
def login_page(driver, base_url):
    return LoginPage(driver).load(base_url)


@pytest.fixture
def inventory_page(driver, login_page):
    """A browser already logged in as the standard user."""
    login_page.login(data.STANDARD_USER, data.PASSWORD)
    page = InventoryPage(driver)
    assert page.is_loaded(), "Precondition failed: could not log in"
    return page


@pytest.fixture
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture
def checkout_page(driver):
    return CheckoutPage(driver)


# ---------- failure evidence ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"{item.name}_{stamp}.png".replace("/", "_").replace("[", "_").replace("]", "")
            drv.save_screenshot(os.path.join(SCREENSHOT_DIR, name))
            try:
                from pytest_html import extras

                report.extras = getattr(report, "extras", []) + [
                    extras.png(drv.get_screenshot_as_base64())
                ]
            except Exception:
                pass
