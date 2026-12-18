from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USER_ID_FIELD = (By.NAME, "uid")
    PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def load(self, base_url: str):
        self.open(base_url)

    def is_user_id_visible(self) -> bool:
        return self.is_visible(self.USER_ID_FIELD)

    def is_password_visible(self) -> bool:
        return self.is_visible(self.PASSWORD_FIELD)

    def is_login_button_visible(self) -> bool:
        return self.is_visible(self.LOGIN_BUTTON)

    def is_reset_button_visible(self) -> bool:
        return self.is_visible(self.RESET_BUTTON)

    def login(self, user_id: str, password: str):
        self.type_text(self.USER_ID_FIELD, user_id)
        self.type_text(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BUTTON)
