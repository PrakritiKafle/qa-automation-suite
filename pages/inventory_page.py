import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


def slug(product_name):
    """'Sauce Labs Backpack' -> 'sauce-labs-backpack' (used in button ids)."""
    return product_name.lower().replace(" ", "-")


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BTN = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def is_loaded(self):
        return self.is_visible(self.TITLE) and self.text_of(self.TITLE) == "Products"

    def product_count(self):
        return len(self.find_all(self.ITEMS))

    def product_names(self):
        return [e.text for e in self.find_all(self.NAMES)]

    def product_prices(self):
        return [float(re.sub(r"[^\d.]", "", e.text)) for e in self.find_all(self.PRICES)]

    def sort_by(self, value):
        """value: 'az' | 'za' | 'lohi' | 'hilo'"""
        Select(self.find(self.SORT)).select_by_value(value)

    def add_to_cart(self, product_name):
        self.click((By.ID, f"add-to-cart-{slug(product_name)}"))

    def remove_from_cart(self, product_name):
        self.click((By.ID, f"remove-{slug(product_name)}"))

    def cart_count(self):
        if not self.is_visible(self.CART_BADGE, timeout=2):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BTN)
        self.click(self.LOGOUT)
