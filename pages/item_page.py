from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ItemPage(BasePage):
    """Product detail page."""

    NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    DESCRIPTION = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    ADD = (By.CSS_SELECTOR, "[data-test='add-to-cart']")
    REMOVE = (By.CSS_SELECTOR, "[data-test='remove']")
    BACK = (By.CSS_SELECTOR, "[data-test='back-to-products']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def name(self) -> str:
        return self.text_of(self.NAME)

    def price(self) -> float:
        return float(self.text_of(self.PRICE).replace("$", ""))

    def description(self) -> str:
        return self.text_of(self.DESCRIPTION)

    def add_to_cart(self) -> None:
        self.click(self.ADD)
        self.wait.until(EC.visibility_of_element_located(self.REMOVE))

    def cart_count(self) -> int:
        if not self.driver.find_elements(*self.CART_BADGE):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def back_to_inventory(self):
        from pages.inventory_page import InventoryPage

        self.click(self.BACK)
        page = InventoryPage(self.driver, self.wait._timeout)
        page.visible(InventoryPage.ITEM_NAMES)
        return page
