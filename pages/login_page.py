from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Complete reference Page Object for the SauceDemo login screen."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Lazy locators: evaluated only when an action or assertion runs.
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_banner = page.locator('[data-test="error"]')

    def open(self) -> "LoginPage":
        """Open the login page and return self for fluent chaining."""
        self.goto("/")
        return self

    def login(self, username: str, password: str) -> None:
        """Fill credentials and submit the login form."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def expect_error_contains(self, text: str) -> None:
        """Assert the login error banner is visible and contains text."""
        expect(self.error_banner).to_be_visible()
        expect(self.error_banner).to_contain_text(text)
