from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    def open(self, url: str):
        self.driver.get(url)

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text: str):
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator) -> bool:
        try:
            self.find_visible(locator)
            return True
        except TimeoutException:
            return False

    def get_title(self) -> str:
        return self.driver.title

    def wait_for_title(self, title: str) -> bool:
        try:
            return self.wait.until(EC.title_is(title))
        except TimeoutException:
            return False

    def wait_for_url_contains(self, fragment: str) -> bool:
        try:
            return self.wait.until(EC.url_contains(fragment))
        except TimeoutException:
            return False

    def get_text(self, locator) -> str:
        return self.find_visible(locator).text
