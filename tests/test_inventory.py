import pytest
from playwright.sync_api import expect

from pages import InventoryPage


@pytest.mark.smoke
def test_add_item_to_cart_updates_badge(logged_in_inventory: InventoryPage) -> None:
    item_name = "Sauce Labs Backpack"

    logged_in_inventory.add_item_to_cart(item_name)

    expect(logged_in_inventory.cart_badge).to_have_text("1")
    expect(
        logged_in_inventory.get_item_card(item_name).get_by_role(
            "button", name="Remove"
        )
    ).to_be_visible()


@pytest.mark.exercise
@pytest.mark.skip(
    reason="Exercise 1: Implement InventoryPage.remove_item_from_cart and remove this skip"
)
def test_add_and_remove_item_clears_cart_badge(
    logged_in_inventory: InventoryPage,
) -> None:
    item_name = "Sauce Labs Backpack"

    logged_in_inventory.add_item_to_cart(item_name)
    expect(logged_in_inventory.cart_badge).to_have_text("1")

    logged_in_inventory.remove_item_from_cart(item_name)
    expect(logged_in_inventory.cart_badge).to_be_hidden()


@pytest.mark.exercise
@pytest.mark.skip(
    reason="Exercise 2: Implement InventoryPage.sort_by and get_item_prices and remove this skip"
)
def test_sort_products_low_to_high(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.sort_by("lohi")
    prices = logged_in_inventory.get_item_prices()

    assert len(prices) > 1
    assert prices == sorted(prices)
