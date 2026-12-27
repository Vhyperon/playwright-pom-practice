import re

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object for the SauceDemo products catalog (partial reference + Exercises 1-3)."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.locator('[data-test="title"]')
        self.inventory_items = page.locator('[data-test="inventory-item"]')
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    def expect_loaded(self) -> None:
        """Assert the inventory page URL and heading are visible."""
        self.expect_url(re.compile(r".*/inventory\.html$"))
        expect(self.title).to_have_text("Products")

    def get_item_card(self, item_name: str) -> Locator:
        """Return the locator scoped to a single product card matching item_name."""
        return self.inventory_items.filter(has_text=item_name)

    def add_item_to_cart(self, item_name: str) -> None:
        """Click the 'Add to cart' button inside the matching product card."""
        card = self.get_item_card(item_name)
        card.get_by_role("button", name="Add to cart").click()

    def remove_item_from_cart(self, item_name: str) -> None:
        """TODO (Exercise 1): Remove an item from the cart directly from the inventory page.

        Hint: Use self.get_item_card(item_name) and click the button with role name "Remove".
        """
        raise NotImplementedError(
            "Exercise 1: Implement InventoryPage.remove_item_from_cart(item_name)."
        )

    def sort_by(self, option_value: str) -> None:
        """TODO (Exercise 2): Select a sort option by value ("az", "za", "lohi", "hilo").

        Hint: Use self.sort_dropdown.select_option(option_value).
        """
        raise NotImplementedError(
            "Exercise 2: Implement InventoryPage.sort_by(option_value)."
        )

    def get_item_prices(self) -> list[float]:
        """TODO (Exercise 2): Read all displayed item prices as floats (e.g., '$29.99' -> 29.99).

        Hint: Call self.item_prices.all_inner_texts(), strip '$', and convert each to float.
        """
        raise NotImplementedError(
            "Exercise 2: Implement InventoryPage.get_item_prices()."
        )

    def open_cart(self) -> None:
        """TODO (Exercise 3): Navigate to the shopping cart by clicking self.cart_link."""
        raise NotImplementedError(
            "Exercise 3: Implement InventoryPage.open_cart()."
        )
