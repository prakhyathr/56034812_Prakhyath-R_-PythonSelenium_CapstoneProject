from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ManagerHomePage(BasePage):
    URL_FRAGMENT = "Managerhomepage"
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def is_loaded(self, expected_title: str) -> bool:
        return self.wait_for_url_contains(self.URL_FRAGMENT) and self.wait_for_title(expected_title)

    def is_manager_link_visible(self) -> bool:
        return self.is_visible(self.MANAGER_LINK)

    def is_new_customer_link_visible(self) -> bool:
        return self.is_visible(self.NEW_CUSTOMER_LINK)
