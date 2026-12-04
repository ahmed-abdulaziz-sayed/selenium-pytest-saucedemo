from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT = (By.CSS_SELECTOR, "[data-test='checkout']")

    def item_names(self) -> list[str]:
        self.visible(self.CHECKOUT)
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def remove(self, product_name: str) -> None:
        slug = product_name.lower().replace(" ", "-")
        locator = (By.CSS_SELECTOR, f"[data-test='remove-{slug}']")
        self.click(locator)
        self.wait.until(EC.invisibility_of_element_located(locator))

    def checkout(self) -> None:
        self.click(self.CHECKOUT)
