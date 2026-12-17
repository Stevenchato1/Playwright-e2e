"""Page object for a Demoblaze product detail page."""
from .base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART = "a:text-is('Add to cart')"

    def add_to_cart(self) -> str:
        """Click 'Add to cart' and return the confirmation dialog text."""
        with self.page.expect_event("dialog", timeout=self.timeout_ms) as dialog_info:
            self.page.locator(self.ADD_TO_CART).click()
        dialog = dialog_info.value
        message = dialog.message
        dialog.accept()
        return message
