from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    QUANTITIES = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    CHECKOUT = (By.CSS_SELECTOR, "[data-test='checkout']")
    CONTINUE_SHOPPING = (By.CSS_SELECTOR, "[data-test='continue-shopping']")

    def item_names(self) -> list[str]:
        self.visible(self.CHECKOUT)
        return self.texts(self.ITEM_NAMES)

    def item_prices(self) -> list[float]:
        self.visible(self.CHECKOUT)
        return [float(t.replace("$", "")) for t in self.texts(self.ITEM_PRICES)]

    def quantities(self) -> list[int]:
        self.visible(self.CHECKOUT)
        return [int(t) for t in self.texts(self.QUANTITIES)]

    def price_of(self, product_name: str) -> float:
        return self.item_prices()[self.item_names().index(product_name)]

    def remove(self, product_name: str) -> None:
        slug = product_name.lower().replace(" ", "-")
        locator = (By.CSS_SELECTOR, f"[data-test='remove-{slug}']")
        self.click(locator)
        self.wait.until(EC.invisibility_of_element_located(locator))
        self.wait.until(lambda _: product_name not in self.item_names())

    def continue_shopping(self):
        from pages.inventory_page import InventoryPage

        self.click(self.CONTINUE_SHOPPING)
        page = InventoryPage(self.driver, self.wait._timeout)
        page.visible(InventoryPage.ITEM_NAMES)
        return page

    def checkout(self) -> None:
        self.click(self.CHECKOUT)
