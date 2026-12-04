import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def inventory(driver, base_url):
    LoginPage(driver).open(base_url).login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    assert page.title() == "Products"
    return page


@pytest.mark.smoke
def test_inventory_lists_six_products(inventory):
    assert len(inventory.item_names()) == 6


def test_sort_price_low_to_high(inventory):
    inventory.sort_by("Price (low to high)")
    prices = inventory.item_prices()
    assert prices == sorted(prices)


def test_sort_name_z_to_a(inventory):
    inventory.sort_by("Name (Z to A)")
    names = inventory.item_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.smoke
def test_add_item_updates_cart(inventory, driver):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 1
    inventory.open_cart()
    assert CartPage(driver).item_names() == ["Sauce Labs Backpack"]
