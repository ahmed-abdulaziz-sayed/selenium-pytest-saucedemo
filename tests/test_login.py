import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PASSWORD = "secret_sauce"  # public demo credentials published on the site's login page


@pytest.mark.smoke
def test_valid_user_reaches_inventory(driver, base_url):
    LoginPage(driver).open(base_url).login("standard_user", PASSWORD)
    assert InventoryPage(driver).title() == "Products"


def test_locked_out_user_sees_error(driver, base_url):
    page = LoginPage(driver).open(base_url)
    page.login("locked_out_user", PASSWORD)
    assert "locked out" in page.error_message().lower()


@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("standard_user", "wrong_password", "do not match"),
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_invalid_credentials_show_error(driver, base_url, username, password, expected):
    page = LoginPage(driver).open(base_url)
    page.login(username, password)
    assert expected in page.error_message()
