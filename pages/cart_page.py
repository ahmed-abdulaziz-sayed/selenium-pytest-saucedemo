from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT = (By.CSS_SELECTOR, "[data-test='checkout']")

    def item_names(self):
        self.visible(self.CHECKOUT)
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]
