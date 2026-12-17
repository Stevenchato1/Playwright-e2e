"""Page object for the Demoblaze home page: header, login modal, categories and product grid."""
from playwright.sync_api import expect

from .base_page import BasePage


class HomePage(BasePage):
    LOGIN_LINK = "#login2"
    LOGIN_USERNAME = "#loginusername"
    LOGIN_PASSWORD = "#loginpassword"
    LOGIN_SUBMIT = "button[onclick='logIn()']"
    LOGIN_MODAL = "#logInModal"
    WELCOME_USER = "#nameofuser"
    CART_LINK = "#cartur"
    PRODUCT_TITLES = "#tbodyid .card-title a"

    def open(self, url: str):
        self.page.goto(url)
        expect(self.page.locator(self.LOGIN_LINK)).to_be_visible(timeout=self.timeout_ms)

    def login(self, username: str, password: str):
        """Log in and wait until Demoblaze confirms it (welcome text shown, modal closed).

        Demoblaze logs in asynchronously: on success it reloads the page; on failure it shows an
        alert ("Wrong password." / "User does not exist.") and leaves the modal open.
        """
        alerts: list[str] = []

        def on_dialog(dialog):
            alerts.append(dialog.message)
            dialog.accept()

        self.page.on("dialog", on_dialog)
        try:
            self.page.locator(self.LOGIN_LINK).click()
            self.page.locator(self.LOGIN_USERNAME).fill(username)
            self.page.locator(self.LOGIN_PASSWORD).fill(password)
            self.page.locator(self.LOGIN_SUBMIT).click()
            try:
                expect(self.page.locator(self.WELCOME_USER)).to_contain_text(
                    "Welcome", timeout=self.timeout_ms
                )
            except AssertionError:
                detail = f" Demoblaze said: '{alerts[-1]}'" if alerts else ""
                raise AssertionError(f"Login failed for user '{username}'.{detail}") from None
        finally:
            self.page.remove_listener("dialog", on_dialog)
        expect(self.page.locator(self.LOGIN_MODAL)).to_be_hidden(timeout=self.timeout_ms)

    def welcome_text(self) -> str:
        welcome = self.page.locator(self.WELCOME_USER)
        expect(welcome).to_contain_text("Welcome", timeout=self.timeout_ms)
        return welcome.inner_text()

    def select_category(self, name: str):
        # Demoblaze never reaches "networkidle", so wait for the category API call instead.
        with self.page.expect_response(lambda r: "/bycat" in r.url, timeout=self.timeout_ms):
            self.page.locator(f"div.list-group a:text-is('{name}')").click()
        expect(self.page.locator(self.PRODUCT_TITLES).first).to_be_visible(timeout=self.timeout_ms)

    def product_count(self) -> int:
        return self.page.locator(self.PRODUCT_TITLES).count()

    def open_product(self, name: str):
        self.page.locator(f"#tbodyid h4 a:text-is('{name}')").click()

    def open_cart(self):
        self.page.locator(self.CART_LINK).click()
