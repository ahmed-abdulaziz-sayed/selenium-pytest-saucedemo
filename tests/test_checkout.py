from __future__ import annotations

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def checkout(inventory: InventoryPage, driver) -> CheckoutPage:
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    CartPage(driver).checkout()
    return CheckoutPage(driver)


@pytest.mark.smoke
@pytest.mark.positive
def test_complete_purchase(checkout: CheckoutPage):
    checkout.fill_details("Sample", "Tester", "12345")
    assert checkout.total_text() == "Total: $32.39"
    assert checkout.finish() == "Thank you for your order!"


@pytest.mark.negative
@pytest.mark.parametrize(
    "first, last, postal, expected",
    [
        ("", "Tester", "12345", "First Name is required"),
        ("Sample", "", "12345", "Last Name is required"),
        ("Sample", "Tester", "", "Postal Code is required"),
    ],
    ids=["no-first-name", "no-last-name", "no-postal-code"],
)
def test_required_checkout_fields(checkout: CheckoutPage, first: str, last: str, postal: str, expected: str):
    checkout.fill_details(first, last, postal)
    assert expected in checkout.error_message()
