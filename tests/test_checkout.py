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


@pytest.mark.positive
def test_order_summary_adds_up(checkout: CheckoutPage):
    """subtotal + tax must equal the total shown, to the cent."""
    checkout.fill_details("Sample", "Tester", "12345")
    subtotal, tax, total = checkout.amounts()
    assert subtotal == pytest.approx(29.99)
    assert tax > 0
    assert subtotal + tax == pytest.approx(total, abs=0.005)


@pytest.mark.positive
def test_two_products_in_the_order_summary(inventory: InventoryPage, driver):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    prices = [inventory.price_of("Sauce Labs Backpack"), inventory.price_of("Sauce Labs Bike Light")]
    inventory.open_cart()
    CartPage(driver).checkout()
    page = CheckoutPage(driver)
    page.fill_details("Sample", "Tester", "12345")
    assert sorted(page.overview_item_names()) == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    subtotal, tax, total = page.amounts()
    assert subtotal == pytest.approx(sum(prices), abs=0.005)
    assert total == pytest.approx(subtotal + tax, abs=0.005)


@pytest.mark.positive
def test_order_confirmation_page(checkout: CheckoutPage):
    checkout.fill_details("Sample", "Tester", "12345")
    checkout.finish()
    assert "dispatched" in checkout.complete_text().lower()


@pytest.mark.positive
def test_back_home_from_the_confirmation_page(checkout: CheckoutPage):
    checkout.fill_details("Sample", "Tester", "12345")
    checkout.finish()
    page = checkout.back_home()
    assert page.title() == "Products"
    assert page.cart_count() == 0


@pytest.mark.positive
def test_cancel_on_the_details_step_returns_to_the_cart(checkout: CheckoutPage, driver):
    checkout.cancel()
    assert "cart.html" in driver.current_url
    assert CartPage(driver).item_names() == ["Sauce Labs Backpack"]


@pytest.mark.positive
def test_cancel_on_the_overview_step_returns_to_the_product_list(checkout: CheckoutPage, driver):
    checkout.fill_details("Sample", "Tester", "12345")
    checkout.cancel()
    assert "inventory.html" in driver.current_url
