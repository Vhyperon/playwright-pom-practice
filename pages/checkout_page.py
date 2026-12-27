from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Starter Page Object for the SauceDemo checkout flow (Exercise 4)."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Step 1: Customer information
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.error_banner = page.locator('[data-test="error"]')

        # Step 2: Overview
        self.finish_button = page.locator('[data-test="finish"]')
        self.subtotal_label = page.locator('[data-test="subtotal-label"]')

        # Step 3: Confirmation
        self.complete_header = page.locator('[data-test="complete-header"]')

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """TODO (Exercise 4): Fill customer details and click Continue.

        Hint: Fill first_name_input, last_name_input, postal_code_input, then click continue_button.
        """
        raise NotImplementedError(
            "Exercise 4: Implement CheckoutPage.fill_customer_info(...)."
        )

    def finish_order(self) -> None:
        """TODO (Exercise 4): Click self.finish_button on the overview step."""
        raise NotImplementedError("Exercise 4: Implement CheckoutPage.finish_order().")

    def expect_order_complete(self) -> None:
        """TODO (Exercise 4): Assert the confirmation URL and 'Thank you for your order!' header.

        Hint: Check URL matches r'.*/checkout-complete\\.html$' and self.complete_header text.
        """
        raise NotImplementedError(
            "Exercise 4: Implement CheckoutPage.expect_order_complete()."
        )
