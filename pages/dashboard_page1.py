from selenium.webdriver.common.by import By
from .base_page import BasePage

class DashboardPage1(BasePage):
    PIM_MAIN = (By.XPATH, "//span[text()='PIM']/..")
    LOGOUT_MENU = (By.XPATH, "//span[@class='oxd-userdropdown-tab']")
    LOGOUT_BUTTON = (By.XPATH, "//a[text()='Logout']")

    def go_to_pim(self):
        self.click(self.PIM_MAIN)

    def logout(self):
        self.click(self.LOGOUT_MENU)
        self.click(self.LOGOUT_BUTTON)
