# Selenium UI test framework (Python + pytest)

> **Note:** this is a sample project I wrote to demonstrate test framework structure and practice. It runs against a public demo target only ([saucedemo.com](https://www.saucedemo.com)). It is not employer work, not a production deliverable, and contains no proprietary code or data.

A Selenium 4 + pytest framework with page objects, data-driven tests, environment-based configuration, failure screenshots in the HTML report, and CI with a lint gate.

## What it covers (48 tests)
| Area | Cases |
|---|---|
| Login | valid user (positive), locked-out user, wrong password, unknown user, empty fields (negative, driven from `tests/data/login_cases.json`), logout back to the login page, product list refused without a session |
| Inventory | six products listed, four sort orders (parametrised), every product shows a name, price and description, cart badge hidden until something is added, add one / two / all six products, remove from the product list, product detail page (name and price match the list), add from the detail page, reset app state empties the cart |
| Cart | lines and quantities, removing one product keeps the other, cart price matches the product list, continue shopping returns to the list |
| Checkout | complete purchase with total check (positive), missing first name / last name / postal code (negative), subtotal + tax equals the total, two-product order summary, confirmation page, back home from the confirmation, cancel on the details step and on the overview step |

Markers: `smoke`, `positive`, `negative` (`pytest -m smoke`, `pytest -m negative`).

## Structure
```
config.py          settings from environment variables (.env supported), typed dataclass
.env.example       copy to .env; holds the public demo credentials, nothing is hardcoded in tests
conftest.py        fixtures (driver, login_page, logged-in inventory page), failure screenshot hook
pages/             page objects with type hints: Base (explicit waits), Login, Inventory, Item, Cart, Checkout
tests/             test modules by feature, tests/data/ holds test data
pyproject.toml     ruff lint and format settings
requirements*.txt  pinned runtime and dev dependencies
Makefile           install, test, smoke, lint, format
.github/workflows  CI: lint job, then test job, report uploaded as artifact
```

## Run it
Needs Python 3.10+ and Google Chrome (Selenium Manager fetches the driver).
```bash
python -m venv .venv && source .venv/bin/activate
make install
cp .env.example .env
make test        # full run
make smoke       # smoke subset
make lint        # ruff check and format check
HEADLESS=0 make test   # watch the browser
```

## Reporting
Every run writes `reports/report.html` (self-contained, pytest-html). When a test fails, a screenshot and the page URL are embedded in the report, and the PNG is saved in `reports/screenshots/`. CI uploads the `reports/` folder as a build artifact on every run.

## Design notes
- No fixed sleeps. Every wait is on a condition (`pages/base_page.py`).
- Locators prefer the site's `data-test` attributes, or ids where the site has no stable attribute.
- Tests are independent: each starts from a fresh browser and logs in on its own.
- Chrome's password-manager popups are switched off in the driver options, because they can swallow clicks in headless runs.
- The credentials are the public demo ones shown on the site's own login page. They live in `.env` / CI variables, not in the test code.
