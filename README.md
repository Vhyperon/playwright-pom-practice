# Playwright Python + Page Object Model (POM) Practice

A guided starter project for practicing **Playwright with Python (`pytest-playwright`)** and the **Page Object Model (POM)** pattern against [SauceDemo](https://www.saucedemo.com).

## POM Principles Used

- **Lazy locators:** Page Objects store `Locator` objects (using resilient `[data-test="..."]` attributes and role-based queries) in `__init__` rather than querying DOM elements eagerly.
- **Web-first assertions:** Methods and tests use Playwright's `expect(...)` auto-retrying assertions instead of `time.sleep(...)`.
- **Fixture composition:** `tests/conftest.py` injects Page Objects into tests and provides a `logged_in_inventory` fixture to avoid repeating login boilerplate.
- **Separation of concerns:** Selectors and UI actions live in `pages/`; test intent and business assertions live in `tests/`.

## Project Structure

```text
playwright-pom-practice/
├── .github/workflows/
│   └── playwright.yml          # GitHub Actions CI workflow
├── pages/
│   ├── __init__.py             # Re-exports page classes
│   ├── base_page.py            # Shared navigation & URL helpers
│   ├── login_page.py           # Complete reference Page Object
│   ├── inventory_page.py       # Partial reference + Exercises 1–3 TODOs
│   ├── cart_page.py            # Starter skeleton (Exercise 3)
│   └── checkout_page.py        # Starter skeleton (Exercise 4)
├── tests/
│   ├── conftest.py             # Shared credentials & POM fixtures
│   ├── test_login.py           # Working reference tests
│   ├── test_inventory.py       # 1 working test + Exercises 1–2
│   └── test_checkout_flow.py   # Exercises 3–4 (skipped until implemented)
├── pyproject.toml              # Project metadata & pytest defaults
└── requirements.txt            # Python dependencies
```

## Setup (Windows PowerShell)

```powershell
# 1. Create and activate a virtual environment (using uv or Python 3.12)
uv venv --python 3.12
.\.venv\Scripts\Activate.ps1

# 2. Install Python dependencies
uv pip install -r requirements.txt

# 3. Install Playwright Chromium browser
playwright install chromium
```

## Running Tests

```powershell
# Run the test suite (4 reference tests pass, 4 exercises skipped)
pytest -v

# Run only smoke tests
pytest -m smoke -v

# Watch tests execute in a visible browser window
pytest --headed --slowmo 300 -v

# Run on Firefox or WebKit (after installing those browsers)
playwright install firefox webkit
pytest --browser firefox -v

# Open a Playwright trace saved after a failure
playwright show-trace test-results/<test-name>/trace.zip
```

Default `pytest` flags are configured in `pyproject.toml`:

```toml
addopts = "--base-url https://www.saucedemo.com --tracing retain-on-failure --screenshot only-on-failure"
```

## Practice Roadmap

Work through these exercises in order. For each one, implement the `TODO` methods, remove the `@pytest.mark.skip(...)` decorator on the matching test, and run `pytest -v`.

1. **Exercise 1 — Remove item from inventory**
   - Implement `InventoryPage.remove_item_from_cart(item_name)` in `pages/inventory_page.py`.
   - Unskip `test_add_and_remove_item_clears_cart_badge` in `tests/test_inventory.py`.
2. **Exercise 2 — Product sorting**
   - Implement `InventoryPage.sort_by(option_value)` and `InventoryPage.get_item_prices()` in `pages/inventory_page.py`.
   - Unskip `test_sort_products_low_to_high` in `tests/test_inventory.py`.
3. **Exercise 3 — Shopping cart page**
   - Implement `InventoryPage.open_cart()` in `pages/inventory_page.py`.
   - Implement `expect_loaded()`, `get_item_names()`, `remove_item()`, and `proceed_to_checkout()` in `pages/cart_page.py`.
   - Unskip `test_cart_displays_added_items` in `tests/test_checkout_flow.py`.
4. **Exercise 4 — End-to-end checkout**
   - Implement `fill_customer_info()`, `finish_order()`, and `expect_order_complete()` in `pages/checkout_page.py`.
   - Unskip `test_complete_checkout_end_to_end` in `tests/test_checkout_flow.py`.
5. **Bonus Exercise 5 — Negative checkout validation & cross-browser matrix**
   - Add a test verifying that submitting empty customer info shows an error banner on `CheckoutPage`.
   - Add a parametrized test covering missing first name, last name, and postal code.
   - Update `.github/workflows/playwright.yml` with a browser matrix (`chromium`, `firefox`, `webkit`).
