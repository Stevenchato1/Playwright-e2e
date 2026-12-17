"""Facade used by the Behave steps: hides Playwright details behind business actions."""
from pathlib import Path

from playwright.sync_api import Browser, BrowserContext, Playwright, expect, sync_playwright

from .cart_page import CartPage
from .home_page import HomePage
from .product_page import ProductPage


class PlaywrightApp:
    def __init__(self, base_url: str, headless: bool, timeout: int):
        self.base_url = base_url
        self.headless = headless
        self.timeout_ms = timeout * 1000
        self._playwright: Playwright | None = None
        self._browser: Browser | None = None
        self._context: BrowserContext | None = None

    def start(self):
        self._playwright = sync_playwright().start()
        self._browser = self._playwright.chromium.launch(headless=self.headless)
        self._context = self._browser.new_context(viewport={"width": 1920, "height": 1080})
        self.page = self._context.new_page()
        self.page.set_default_timeout(self.timeout_ms)

        self.home = HomePage(self.page, self.timeout_ms)
        self.product = ProductPage(self.page, self.timeout_ms)
        self.cart = CartPage(self.page, self.timeout_ms)

    def stop(self):
        if self._context is not None:
            self._context.close()
        if self._browser is not None:
            self._browser.close()
        if self._playwright is not None:
            self._playwright.stop()

    def screenshot(self, path: Path):
        self.page.screenshot(path=str(path), full_page=True)

    def open_home(self):
        self.home.open(self.base_url)

    def login(self, username: str, password: str):
        self.home.login(username, password)

    def welcome_text(self) -> str:
        return self.home.welcome_text()

    def select_category(self, name: str):
        self.home.select_category(name)

    def product_count(self) -> int:
        return self.home.product_count()

    def add_product_to_cart(self, product: str) -> str:
        self.home.open_product(product)
        return self.product.add_to_cart()

    def open_cart(self):
        self.home.open_cart()

    def cart_contains(self, product: str, timeout_seconds: int | None = None) -> bool:
        timeout_ms = timeout_seconds * 1000 if timeout_seconds else self.timeout_ms
        try:
            expect(self.cart.product_row(product)).to_have_count(1, timeout=timeout_ms)
            return True
        except AssertionError:
            return False

    def remove_product(self, product: str):
        self.cart.delete(product)
        # Demoblaze deletes asynchronously; wait until the row disappears before asserting.
        expect(self.cart.product_row(product)).to_have_count(0, timeout=self.timeout_ms)
