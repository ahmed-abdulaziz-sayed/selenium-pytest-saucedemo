from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


def to_amount(text: str) -> float:
    """'Total: $32.39' -> 32.39"""
    return float(text.split("$")[-1].strip())


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    CANCEL = (By.ID, "cancel")
    BACK_HOME = (By.ID, "back-to-products")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    COMPLETE_TEXT = (By.CSS_SELECTOR, "[data-test='complete-text']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    OVERVIEW_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")

    def fill_details(self, first: str, last: str, postal: str) -> None:
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE)

    def error_message(self) -> str:
        return self.text_of(self.ERROR)

    def total_text(self) -> str:
        return self.text_of(self.TOTAL)

    def amounts(self) -> tuple[float, float, float]:
        """(subtotal, tax, total) as numbers, from the order summary."""
        self.visible(self.TOTAL)
        return (
            to_amount(self.text_of(self.SUBTOTAL)),
            to_amount(self.text_of(self.TAX)),
            to_amount(self.text_of(self.TOTAL)),
        )

    def overview_item_names(self) -> list[str]:
        self.visible(self.FINISH)
        return [e.text for e in self.driver.find_elements(*self.OVERVIEW_NAMES)]

    def finish(self) -> str:
        self.click(self.FINISH)
        return self.text_of(self.COMPLETE_HEADER)

    def complete_text(self) -> str:
        return self.text_of(self.COMPLETE_TEXT)

    def cancel(self) -> None:
        """Cancel the checkout. The app sends you back to the previous step's page."""
        self.click(self.CANCEL)

    def back_home(self):
        from pages.inventory_page import InventoryPage

        self.click(self.BACK_HOME)
        page = InventoryPage(self.driver, self.wait._timeout)
        page.visible(InventoryPage.ITEM_NAMES)
        return page
