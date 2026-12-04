from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    def title(self):
        return self.text_of(self.TITLE)

    def item_names(self):
        self.visible(self.ITEM_NAMES)
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def item_prices(self):
        self.visible(self.ITEM_PRICES)
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.ITEM_PRICES)]

    def sort_by(self, visible_text):
        Select(self.visible(self.SORT)).select_by_visible_text(visible_text)

    def add_to_cart(self, product_name):
        slug = product_name.lower().replace(" ", "-")
        self.click((By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']"))

    def cart_count(self):
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)
