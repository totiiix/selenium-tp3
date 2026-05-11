from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    HEADER   = (By.CLASS_NAME, "complete-header")
    BACK_BTN = (By.ID, "back-to-products")

    def get_confirmation_message(self):
        return self.wait_visible(self.HEADER).text

    def go_back_to_products(self):
        self.wait_clickable(self.BACK_BTN).click()
