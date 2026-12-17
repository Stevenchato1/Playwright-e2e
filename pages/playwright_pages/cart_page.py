"""Page object for the Demoblaze cart page."""
from .base_page import BasePage


class CartPage(BasePage):
    def product_row(self, name: str):
        """Locator for the cart row whose product name matches exactly."""
        return self.page.locator(f"//tbody[@id='tbodyid']/tr[td[2][normalize-space()='{name}']]")

    def delete(self, name: str):
        self.product_row(name).locator("td:nth-child(4) a").click()
