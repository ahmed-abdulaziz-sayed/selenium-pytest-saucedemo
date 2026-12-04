from __future__ import annotations

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class BasePage:
    """Shared helpers. Every wait is on a real condition, no fixed sleeps."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def visible(self, locator: Locator) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: Locator) -> None:
        """Click once the element is clickable, retrying if the page re-renders the element under us."""
        for attempt in range(3):
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                return
            except StaleElementReferenceException:
                if attempt == 2:
                    raise

    def type(self, locator: Locator, text: str) -> None:
        for attempt in range(3):
            try:
                el = self.visible(locator)
                el.clear()
                el.send_keys(text)
                return
            except StaleElementReferenceException:
                if attempt == 2:
                    raise

    def text_of(self, locator: Locator) -> str:
        return self.visible(locator).text

    def texts(self, locator: Locator) -> list[str]:
        """Text of every match, retried while the page re-renders the list."""

        def collect(driver):
            try:
                return ([e.text for e in driver.find_elements(*locator)],)
            except StaleElementReferenceException:
                return False

        return self.wait.until(collect)[0]
