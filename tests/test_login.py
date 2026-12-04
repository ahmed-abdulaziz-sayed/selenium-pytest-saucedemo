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
