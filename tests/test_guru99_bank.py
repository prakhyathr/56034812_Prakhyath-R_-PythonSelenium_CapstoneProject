
import pytest
from pages.login_page import LoginPage
from pages.manager_home_page import ManagerHomePage
from utils.config_reader import ConfigReader
from utils.excel_utils import ExcelUtils

@pytest.fixture
def login_page(driver):
    """Open the login page and return its page object."""
    page = LoginPage(driver)
    page.load(ConfigReader.base_url())
    return page

@pytest.fixture
def manager_home(driver, login_page):
    """Log in with Excel credentials and return the Manager HomePage object."""
    creds = ExcelUtils.read_credentials()
    login_page.login(creds["User ID"], creds["Password"])
    return ManagerHomePage(driver)

class TestGuru99Bank:
    def test_tc1_login_page_title(self, login_page):
        """TC-1: Login page title matches LOGIN_PAGE_TITLE from .env."""
        assert login_page.get_title() == ConfigReader.login_page_title()
        
    def test_tc2_login_page_elements(self, login_page):
        """TC-2: UserID, Password fields and LOGIN, RESET buttons are visible."""
        assert login_page.is_user_id_visible(), "UserID field not visible"
        assert login_page.is_password_visible(), "Password field not visible"
        assert login_page.is_login_button_visible(), "LOGIN button not visible"
        assert login_page.is_reset_button_visible(), "RESET button not visible"

    def test_tc3_successful_login(self, driver, manager_home):
        """TC-3: Login with Excel credentials navigates away from login to Manager HomePage."""
        assert manager_home.wait_for_url_contains(ManagerHomePage.URL_FRAGMENT), \
            f"URL did not change to Manager HomePage. Current: {driver.current_url}"
        assert manager_home.is_manager_link_visible(), "Manager HomePage content not displayed"

    def test_tc4_manager_home_title(self, manager_home):
        """TC-4: Manager HomePage title matches MANAGER_HOME_TITLE from .env."""
        assert manager_home.wait_for_title(ConfigReader.manager_home_title()), \
            f"Unexpected title: {manager_home.get_title()}"

    def test_tc5_manager_home_links(self, manager_home):
        """TC-5: 'Manager' and 'New Customer' links are visible on Manager HomePage."""
        assert manager_home.is_manager_link_visible(), "'Manager' link not visible"
        assert manager_home.is_new_customer_link_visible(), "'New Customer' link not visible"
