from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON   = (By.ID, "login-button")
    ERROR_MESSAGE  = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get("about:blank")
        self.driver.get(self.URL)
        self.wait_clickable(self.LOGIN_BUTTON)

    def login(self, username, password):
        u = self.wait_visible(self.USERNAME_INPUT)
        u.click()
        u.clear()
        u.send_keys(username)
        p = self.wait_visible(self.PASSWORD_INPUT)
        p.click()
        p.send_keys(password)
        self.wait_clickable(self.LOGIN_BUTTON).click()

    def get_error_message(self):
        return self.wait_visible(self.ERROR_MESSAGE).text

    def is_error_displayed(self):
        try:
            el = self.wait.until(lambda d: d.find_element(*self.ERROR_MESSAGE))
            return bool(el.text.strip())
        except Exception:
            return False

    def is_on_login_page(self):
        return self.driver.current_url == self.URL
