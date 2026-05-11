from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Etape 1 — Informations
    FIRST_NAME   = (By.ID, "first-name")
    LAST_NAME    = (By.ID, "last-name")
    POSTAL_CODE  = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")

    # Etape 2 — Recapitulatif
    ITEM_NAMES   = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES  = (By.CLASS_NAME, "inventory_item_price")
    SUBTOTAL     = (By.CLASS_NAME, "summary_subtotal_label")
    TAX          = (By.CLASS_NAME, "summary_tax_label")
    TOTAL        = (By.CLASS_NAME, "summary_total_label")
    FINISH_BTN   = (By.ID, "finish")

    def _fill_react_input(self, locator, value):
        el = self.wait_visible(locator)
        self.driver.execute_script("""
            var setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
            setter.call(arguments[0], arguments[1]);
            arguments[0].dispatchEvent(new Event('input', {bubbles: true}));
        """, el, value)

    def fill_info(self, first, last, postal):
        self._fill_react_input(self.FIRST_NAME, first)
        self._fill_react_input(self.LAST_NAME, last)
        self._fill_react_input(self.POSTAL_CODE, postal)

    def click_continue(self):
        self.driver.execute_script("arguments[0].click();", self.wait_clickable(self.CONTINUE_BTN))

    def get_overview_item_names(self):
        return [el.text for el in self.wait.until(
            lambda d: d.find_elements(*self.ITEM_NAMES)
        )]

    def get_overview_item_price(self):
        prices = self.find_all(self.ITEM_PRICES)
        return prices[0].text if prices else None

    def get_subtotal(self):
        return self.wait_visible(self.SUBTOTAL).text

    def get_tax(self):
        return self.wait_visible(self.TAX).text

    def get_total(self):
        return self.wait_visible(self.TOTAL).text

    def click_finish(self):
        self.driver.execute_script("arguments[0].click();", self.wait_clickable(self.FINISH_BTN))
