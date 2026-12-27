import re

from playwright.sync_api import Page, expect


class BasePage:
    """Shared helpers inherited by every Page Object."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self, path: str = "/") -> None:
        """Navigate to a path relative to pytest's --base-url."""
        self.page.goto(path)

    @property
    def current_url(self) -> str:
        """Return the active page URL."""
        return self.page.url

    def expect_url(self, pattern: str | re.Pattern[str]) -> None:
        """Assert the active page URL matches a string or compiled regex."""
        expect(self.page).to_have_url(pattern)
