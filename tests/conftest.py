import pytest
from playwright.sync_api import Page

from pages import CartPage, CheckoutPage, InventoryPage, LoginPage

# Public SauceDemo demo credentials
STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PASSWORD = "secret_sauce"


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@pytest.fixture
def logged_in_inventory(
    login_page: LoginPage, inventory_page: InventoryPage
) -> InventoryPage:
    """Authenticate as the standard user and return a verified InventoryPage."""
    login_page.open().login(STANDARD_USER, PASSWORD)
    inventory_page.expect_loaded()
    return inventory_page
