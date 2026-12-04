from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    def title(self) -> str:
        return self.text_of(self.TITLE)

    def item_names(self) -> list[str]:
        self.visible(self.ITEM_NAMES)
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def item_prices(self) -> list[float]:
        self.visible(self.ITEM_PRICES)
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def sort_by(self, visible_text: str) -> None:
        Select(self.visible(self.SORT)).select_by_visible_text(visible_text)

    def add_to_cart(self, product_name: str) -> None:
        """Click 'Add to cart' and confirm the button flips to 'Remove'.

        A click can be lost if the page is still settling, so the click is repeated (at most twice more)
        until the page reflects it. This waits on a real condition, not a sleep.
        """
        slug = product_name.lower().replace(" ", "-")
        add = (By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']")
        remove = (By.CSS_SELECTOR, f"[data-test='remove-{slug}']")
        for _ in range(3):
            self.click(add)
            try:
                WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(remove))
                return
            except TimeoutException:
                continue
        raise AssertionError(f"'{product_name}' was not added to the cart")

    def cart_count(self) -> int:
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self) -> None:
        self.click(self.CART_LINK)
