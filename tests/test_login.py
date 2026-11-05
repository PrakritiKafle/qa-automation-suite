import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils import data


@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login_lands_on_inventory(driver, login_page):
    login_page.login(data.STANDARD_USER, data.PASSWORD)
    assert InventoryPage(driver).is_loaded()
    assert "inventory.html" in login_page.current_url


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("not_a_user", "secret_sauce", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("", "", "Username is required"),
    ],
    ids=["bad-password", "unknown-user", "empty-username", "empty-password", "both-empty"],
)
def test_invalid_login_shows_error(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert expected_error in login_page.error_message()


@pytest.mark.negative
@pytest.mark.regression
def test_locked_out_user_is_blocked(login_page):
    login_page.login(data.LOCKED_USER, data.PASSWORD)
    assert "locked out" in login_page.error_message()


@pytest.mark.regression
def test_logout_returns_to_login(inventory_page, login_page):
    inventory_page.logout()
    assert login_page.is_visible(login_page.LOGIN_BTN)


@pytest.mark.negative
@pytest.mark.regression
def test_protected_page_requires_login(driver, base_url):
    driver.get(f"{base_url}/inventory.html")
    assert "when you are logged in" in LoginPage(driver).error_message()
