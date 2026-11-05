import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    ZIP = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH = (By.ID, "finish")

    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME = (By.ID, "back-to-products")

    def fill_info(self, first, last, postal):
        self.type(self.FIRST, first)
        self.type(self.LAST, last)
        self.type(self.ZIP, postal)
        self.click(self.CONTINUE)

    def error_message(self):
        return self.text_of(self.ERROR)

    @staticmethod
    def _money(text):
        return float(re.search(r"\$([\d.]+)", text).group(1))

    def subtotal(self):
        return self._money(self.text_of(self.SUBTOTAL))

    def tax(self):
        return self._money(self.text_of(self.TAX))

    def total(self):
        return self._money(self.text_of(self.TOTAL))

    def finish(self):
        self.click(self.FINISH)

    def confirmation_text(self):
        return self.text_of(self.COMPLETE_HEADER)
