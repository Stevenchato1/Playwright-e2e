"""Base page object for Playwright: holds the page and the default timeout."""
from playwright.sync_api import Page


class BasePage:
    """Helpers shared by every Demoblaze page object."""

    def __init__(self, page: Page, timeout_ms: int):
        self.page = page
        self.timeout_ms = timeout_ms
