from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    PAGE_TITLE    = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE    = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK     = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_MENU   = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK   = (By.ID, "logout_sidebar_link")

    def is_on_inventory_page(self):
        return "inventory" in self.driver.current_url

    def get_title(self):
        return self.wait_visible(self.PAGE_TITLE).text

    def _get_item_element(self, product_name):
        items = self.wait.until(
            EC.presence_of_all_elements_located(self.INVENTORY_ITEMS)
        )
        for item in items:
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            if name == product_name:
                return item
        raise ValueError(f"Produit introuvable : '{product_name}'")

    def get_product_price(self, product_name):
        item = self._get_item_element(product_name)
        return item.find_element(By.CLASS_NAME, "inventory_item_price").text

    def add_to_cart(self, product_name):
        item = self._get_item_element(product_name)
        btn = item.find_element(By.TAG_NAME, "button")
        self.driver.execute_script("arguments[0].click();", btn)

    def is_product_in_cart(self, product_name):
        item = self._get_item_element(product_name)
        btn = item.find_element(By.TAG_NAME, "button")
        return btn.text.strip().lower() == "remove"

    def get_cart_badge_count(self):
        badges = self.find_all(self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def go_to_cart(self):
        self.driver.execute_script("arguments[0].click();", self.wait_clickable(self.CART_LINK))
        self.wait.until(lambda d: "cart" in d.current_url)

    def logout(self):
        self.driver.execute_script("arguments[0].click();", self.wait_clickable(self.BURGER_MENU))
        self.driver.execute_script("arguments[0].click();", self.wait_clickable(self.LOGOUT_LINK))
        self.wait.until(lambda d: "inventory" not in d.current_url)
