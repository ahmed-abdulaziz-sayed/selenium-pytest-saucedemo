from __future__ import annotations

import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

PRODUCTS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]

SORTS = [
    ("Price (low to high)", "price", False),
    ("Price (high to low)", "price", True),
    ("Name (A to Z)", "name", False),
    ("Name (Z to A)", "name", True),
]


@pytest.mark.smoke
@pytest.mark.positive
def test_inventory_lists_six_products(inventory: InventoryPage):
    assert inventory.item_names() == PRODUCTS


@pytest.mark.positive
@pytest.mark.parametrize("label, key, reverse", SORTS, ids=[s[0] for s in SORTS])
def test_sorting(inventory: InventoryPage, label: str, key: str, reverse: bool):
    inventory.sort_by(label)
    values = inventory.item_prices() if key == "price" else inventory.item_names()
    assert values == sorted(values, reverse=reverse)


@pytest.mark.positive
@pytest.mark.parametrize("product", PRODUCTS, ids=[p.split(" ")[-1] for p in PRODUCTS])
def test_every_product_shows_name_price_and_description(inventory: InventoryPage, product: str):
    names = inventory.item_names()
    index = names.index(product)
    assert inventory.item_prices()[index] > 0
    assert len(inventory.item_descriptions()[index]) > 20


@pytest.mark.positive
def test_cart_badge_is_hidden_before_adding_anything(inventory: InventoryPage):
    assert inventory.has_cart_badge() is False
    assert inventory.cart_count() == 0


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
def test_add_every_product(inventory: InventoryPage):
    inventory.add_all_to_cart()
    assert inventory.cart_count() == len(PRODUCTS)


@pytest.mark.positive
def test_remove_item_from_cart(inventory: InventoryPage, driver):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    cart = CartPage(driver)
    cart.remove("Sauce Labs Backpack")
    assert cart.item_names() == []


@pytest.mark.positive
def test_remove_from_the_product_list(inventory: InventoryPage):
    """The list button toggles: Add to cart -> Remove, and the badge follows."""
    inventory.add_to_cart("Sauce Labs Onesie")
    assert inventory.cart_count() == 1
    inventory.remove_from_list("Sauce Labs Onesie")
    assert inventory.cart_count() == 0


@pytest.mark.positive
@pytest.mark.parametrize("product", ["Sauce Labs Backpack", "Sauce Labs Fleece Jacket"])
def test_product_detail_matches_the_list(inventory: InventoryPage, product: str):
    list_price = inventory.price_of(product)
    detail = inventory.open_item(product)
    assert detail.name() == product
    assert detail.price() == list_price
    assert detail.description()


@pytest.mark.positive
def test_add_to_cart_from_the_product_detail_page(inventory: InventoryPage, driver):
    detail = inventory.open_item("Sauce Labs Bolt T-Shirt")
    detail.add_to_cart()
    assert detail.cart_count() == 1
    back = detail.back_to_inventory()
    assert back.cart_count() == 1


@pytest.mark.positive
def test_reset_app_state_empties_the_cart(inventory: InventoryPage):
    inventory.add_to_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 1
    inventory.reset_app_state()
    assert inventory.cart_count() == 0
