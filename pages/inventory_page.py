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
    ITEM_DESCRIPTIONS = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    ITEM_IMAGES = (By.CSS_SELECTOR, "img.inventory_item_img")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    RESET_LINK = (By.ID, "reset_sidebar_link")

    def title(self) -> str:
        return self.text_of(self.TITLE)

    def item_names(self) -> list[str]:
        self.visible(self.ITEM_NAMES)
        return self.texts(self.ITEM_NAMES)

    def item_prices(self) -> list[float]:
        self.visible(self.ITEM_PRICES)
        return [float(t.replace("$", "")) for t in self.texts(self.ITEM_PRICES)]

    def item_descriptions(self) -> list[str]:
        self.visible(self.ITEM_DESCRIPTIONS)
        return self.texts(self.ITEM_DESCRIPTIONS)

    def price_of(self, product_name: str) -> float:
        """Price shown on the product list for one product."""
        index = self.item_names().index(product_name)
        return self.item_prices()[index]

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

    def add_all_to_cart(self) -> None:
        for name in self.item_names():
            self.add_to_cart(name)

    def remove_from_list(self, product_name: str) -> None:
        """Remove a product using the button on the product list (not the cart page)."""
        slug = product_name.lower().replace(" ", "-")
        add = (By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']")
        remove = (By.CSS_SELECTOR, f"[data-test='remove-{slug}']")
        self.click(remove)
        self.wait.until(EC.visibility_of_element_located(add))

    def open_item(self, product_name: str):
        from pages.item_page import ItemPage

        self.click((By.LINK_TEXT, product_name))
        page = ItemPage(self.driver, self.wait._timeout)
        page.visible(ItemPage.NAME)
        return page

    def has_cart_badge(self) -> bool:
        return len(self.driver.find_elements(*self.CART_BADGE)) > 0

    def cart_count(self) -> int:
        return int(self.text_of(self.CART_BADGE)) if self.has_cart_badge() else 0

    def open_cart(self) -> None:
        self.click(self.CART_LINK)

    def open_menu(self) -> None:
        self.click(self.MENU_BUTTON)

    def logout(self) -> None:
        self.open_menu()
        self.click(self.LOGOUT_LINK)

    def reset_app_state(self) -> None:
        self.open_menu()
        self.click(self.RESET_LINK)
        self.click((By.ID, "react-burger-cross-btn"))
