from __future__ import annotations

import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

SORTS = [
    ("Price (low to high)", "price", False),
    ("Price (high to low)", "price", True),
    ("Name (A to Z)", "name", False),
    ("Name (Z to A)", "name", True),
]


@pytest.mark.smoke
@pytest.mark.positive
def test_inventory_lists_six_products(inventory: InventoryPage):
    assert len(inventory.item_names()) == 6


@pytest.mark.positive
@pytest.mark.parametrize("label, key, reverse", SORTS, ids=[s[0] for s in SORTS])
def test_sorting(inventory: InventoryPage, label: str, key: str, reverse: bool):
    inventory.sort_by(label)
    values = inventory.item_prices() if key == "price" else inventory.item_names()
    assert values == sorted(values, reverse=reverse)


@pytest.mark.smoke
@pytest.mark.positive
def test_add_item_updates_cart(inventory: InventoryPage, driver):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 1
    inventory.open_cart()
    assert CartPage(driver).item_names() == ["Sauce Labs Backpack"]


@pytest.mark.positive
def test_add_two_items(inventory: InventoryPage, driver):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    assert inventory.cart_count() == 2
    inventory.open_cart()
    assert sorted(CartPage(driver).item_names()) == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


@pytest.mark.positive
def test_remove_item_from_cart(inventory: InventoryPage, driver):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.remove("Sauce Labs Backpack")
    assert cart.item_names() == []
