# Selenium UI test suite (Python + pytest)

> **Note:** this is a sample project I wrote to demonstrate test framework structure and practice. It runs against a public demo target only. It is not employer work, not a production deliverable, and contains no proprietary code or data.

A small UI automation suite for the public demo shop [saucedemo.com](https://www.saucedemo.com). It shows how I structure a Selenium project: page objects, explicit waits, parametrised tests and an HTML report.

## What it covers
- Login: valid user, locked-out user, wrong password, empty fields (parametrised)
- Inventory: product count, sort by price and name
- Cart: add an item, check the badge, check the cart contents

## Structure
```
pages/        page objects (BasePage with explicit-wait helpers, Login, Inventory, Cart)
tests/        test modules, one per feature area
conftest.py   driver fixture (headless Chrome by default)
pytest.ini    markers and HTML report options
.github/      CI workflow
```

## Run it
Needs Python 3.9+ and Google Chrome (Selenium Manager downloads the matching driver).
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                 # full run, writes report.html
pytest -m smoke        # smoke subset
HEADLESS=0 pytest      # watch the browser
```

## Design notes
- No fixed sleeps. Every wait is on a condition (see `pages/base_page.py`).
- Locators use the site's `data-test` attributes, which are stable.
- Tests are independent: each one logs in on its own and leaves no state behind.
- The credentials used are the public demo ones shown on the site's own login page.
