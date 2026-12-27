from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):
    """Starter Page Object for the SauceDemo shopping cart (Exercise 3)."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.locator('[data-test="title"]')
        self.cart_items = page.locator('[data-test="inventory-item"]')
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.continue_shopping_button = page.locator('[data-test="continue-shopping"]')

    def expect_loaded(self) -> None:
        """TODO (Exercise 3): Assert the URL matches r'.*/cart\\.html$' and title is 'Your Cart'.

        Hint: Use self.expect_url(re.compile(...)) and expect(self.title).to_have_text(...).
        """
        raise NotImplementedError("Exercise 3: Implement CartPage.expect_loaded().")

    def get_item_names(self) -> list[str]:
        """TODO (Exercise 3): Return the visible item names currently in the cart.

        Hint: Return self.item_names.all_inner_texts().
        """
        raise NotImplementedError("Exercise 3: Implement CartPage.get_item_names().")

    def remove_item(self, item_name: str) -> None:
        """TODO (Exercise 3): Remove the named item from the cart.

        Hint: Filter self.cart_items with has_text=item_name and click button 'Remove'.
        """
        raise NotImplementedError(
            "Exercise 3: Implement CartPage.remove_item(item_name)."
        )

    def proceed_to_checkout(self) -> None:
        """TODO (Exercise 3): Click self.checkout_button to begin checkout."""
        raise NotImplementedError(
            "Exercise 3: Implement CartPage.proceed_to_checkout()."
        )
