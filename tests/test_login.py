from __future__ import annotations

import json
from pathlib import Path

import pytest

from config import Settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

CASES = json.loads((Path(__file__).parent / "data" / "login_cases.json").read_text())


@pytest.mark.smoke
@pytest.mark.positive
def test_valid_user_reaches_inventory(driver, login_page: LoginPage, settings: Settings):
    login_page.login(settings.user, settings.password)
    assert InventoryPage(driver, settings.timeout).title() == "Products"


@pytest.mark.negative
def test_locked_out_user_sees_error(login_page: LoginPage, settings: Settings):
    login_page.login(settings.locked_user, settings.password)
    assert "locked out" in login_page.error_message().lower()


@pytest.mark.negative
@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_invalid_credentials_show_error(login_page: LoginPage, case: dict):
    login_page.login(case["username"], case["password"])
    assert case["expected"] in login_page.error_message()


@pytest.mark.negative
def test_missing_username_is_reported_first(login_page: LoginPage, settings: Settings):
    """With both fields empty the form reports the username, not the password."""
    login_page.login("", "")
    assert "Username is required" in login_page.error_message()


@pytest.mark.negative
def test_password_only_missing(login_page: LoginPage, settings: Settings):
    login_page.login(settings.user, "")
    assert "Password is required" in login_page.error_message()


@pytest.mark.smoke
@pytest.mark.positive
def test_logout_returns_to_login_page(driver, inventory: InventoryPage, settings: Settings):
    inventory.logout()
    assert LoginPage(driver, settings.timeout).visible(LoginPage.LOGIN_BUTTON).is_displayed()
    assert driver.current_url.rstrip("/") == settings.base_url.rstrip("/")


@pytest.mark.negative
def test_product_list_requires_login(driver, settings: Settings):
    """Opening the product list directly without a session is refused."""
    driver.get(f"{settings.base_url.rstrip('/')}/inventory.html")
    login = LoginPage(driver, settings.timeout)
    assert "when you are logged in" in login.error_message()
    assert driver.current_url.rstrip("/") == settings.base_url.rstrip("/")
