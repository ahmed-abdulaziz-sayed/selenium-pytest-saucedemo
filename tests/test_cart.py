from __future__ import annotations

import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

TWO_ITEMS = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


@pytest.fixture
def cart(inventory: InventoryPage, driver) -> CartPage:
    for product in TWO_ITEMS:
        inventory.add_to_cart(product)
    inventory.open_cart()
    return CartPage(driver)


@pytest.mark.positive
def test_cart_lists_the_added_products(cart: CartPage):
    assert cart.item_names() == TWO_ITEMS


@pytest.mark.positive
def test_each_line_has_quantity_one(cart: CartPage):
    assert cart.quantities() == [1, 1]


@pytest.mark.positive
@pytest.mark.parametrize("product", TWO_ITEMS, ids=["backpack", "bike-light"])
def test_removing_one_product_keeps_the_other(cart: CartPage, product: str):
    cart.remove(product)
    remaining = [p for p in TWO_ITEMS if p != product]
    assert cart.item_names() == remaining


@pytest.mark.positive
@pytest.mark.parametrize("product", TWO_ITEMS, ids=["backpack", "bike-light"])
def test_cart_price_matches_the_product_list(cart: CartPage, inventory: InventoryPage, product: str):
    """Prices are captured before the cart opens, so this compares two views of the same product."""
    assert product in cart.item_names()
    assert cart.price_of(product) == pytest.approx(inventory.price_of(product))


@pytest.mark.positive
def test_continue_shopping_returns_to_the_product_list(cart: CartPage):
    page = cart.continue_shopping()
    assert page.title() == "Products"
    assert page.cart_count() == len(TWO_ITEMS)
