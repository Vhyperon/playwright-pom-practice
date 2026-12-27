import pytest

from pages import InventoryPage, LoginPage
from tests.conftest import LOCKED_OUT_USER, PASSWORD, STANDARD_USER


@pytest.mark.smoke
def test_valid_login_navigates_to_inventory(
    login_page: LoginPage, inventory_page: InventoryPage
) -> None:
    login_page.open().login(STANDARD_USER, PASSWORD)
    inventory_page.expect_loaded()


def test_locked_out_user_sees_error_message(login_page: LoginPage) -> None:
    login_page.open().login(LOCKED_OUT_USER, PASSWORD)
    login_page.expect_error_contains("Sorry, this user has been locked out.")


def test_invalid_credentials_show_error_message(login_page: LoginPage) -> None:
    login_page.open().login(STANDARD_USER, "wrong_password")
    login_page.expect_error_contains("Username and password do not match")
