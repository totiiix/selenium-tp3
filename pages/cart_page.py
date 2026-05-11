from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS    = (By.CLASS_NAME, "cart_item")
    ITEM_NAME     = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE    = (By.CLASS_NAME, "inventory_item_price")
    CHECKOUT_BTN  = (By.ID, "checkout")

    def get_item_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAME)]

    def get_item_price(self, product_name):
        items = self.find_all(self.CART_ITEMS)
        for item in items:
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            if name == product_name:
                return item.find_element(By.CLASS_NAME, "inventory_item_price").text
        return None

    def is_product_present(self, product_name):
        return product_name in self.get_item_names()

    def click_checkout(self):
        self.driver.execute_script("arguments[0].click();", self.wait_clickable(self.CHECKOUT_BTN))
