import pytest

from pages import CartPage, CheckoutPage, InventoryPage


@pytest.mark.exercise
@pytest.mark.skip(
    reason="Exercise 3: Implement CartPage methods and InventoryPage.open_cart, then remove this skip"
)
def test_cart_displays_added_items(
    logged_in_inventory: InventoryPage, cart_page: CartPage
) -> None:
    items = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    for item in items:
        logged_in_inventory.add_item_to_cart(item)

    logged_in_inventory.open_cart()
    cart_page.expect_loaded()

    assert cart_page.get_item_names() == items


@pytest.mark.exercise
@pytest.mark.skip(
    reason="Exercise 4: Implement CheckoutPage methods and remove this skip"
)
def test_complete_checkout_end_to_end(
    logged_in_inventory: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    logged_in_inventory.add_item_to_cart("Sauce Labs Backpack")
    logged_in_inventory.open_cart()

    cart_page.expect_loaded()
    cart_page.proceed_to_checkout()

    checkout_page.fill_customer_info("Jane", "Doe", "10001")
    checkout_page.finish_order()
    checkout_page.expect_order_complete()
