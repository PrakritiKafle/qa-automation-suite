from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import slug


class CartPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def item_names(self):
        if not self.is_visible(self.TITLE):
            return []
        return [e.text for e in self.driver.find_elements(*self.NAMES)]

    def remove(self, product_name):
        self.click((By.ID, f"remove-{slug(product_name)}"))

    def checkout(self):
        self.click(self.CHECKOUT)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)
