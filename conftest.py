from __future__ import annotations

import base64
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver

from config import Settings, load_settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

SCREENSHOT_DIR = Path("reports/screenshots")


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def base_url(settings: Settings) -> str:
    return settings.base_url


@pytest.fixture
def driver(request: pytest.FixtureRequest, settings: Settings):
    options = Options()
    if settings.headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")
    # Stop Chrome's password-manager and leak-check popups from swallowing clicks.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)  # explicit waits only, see pages/base_page.py
    request.node.driver = drv
    yield drv
    drv.quit()


@pytest.fixture
def login_page(driver: WebDriver, settings: Settings) -> LoginPage:
    return LoginPage(driver, settings.timeout).open(settings.base_url)


@pytest.fixture
def inventory(driver: WebDriver, settings: Settings, login_page: LoginPage) -> InventoryPage:
    """A logged-in standard user on the product list."""
    login_page.login(settings.user, settings.password)
    page = InventoryPage(driver, settings.timeout)
    assert page.title() == "Products"
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """On a failed test, save a screenshot and embed it in the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or report.passed:
        return
    drv = getattr(item, "driver", None)
    if drv is None:
        return
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    name = item.nodeid.replace("/", "_").replace("::", "__").replace("[", "_").replace("]", "")
    png = drv.get_screenshot_as_png()
    (SCREENSHOT_DIR / f"{name}.png").write_bytes(png)
    try:
        from pytest_html import extras

        report.extras = getattr(report, "extras", []) + [
            extras.png(base64.b64encode(png).decode("ascii"), "screenshot on failure"),
            extras.url(drv.current_url, "page URL"),
        ]
    except ImportError:
        pass
