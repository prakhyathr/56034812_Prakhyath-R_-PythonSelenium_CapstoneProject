"""Loads configuration values from the .env file so nothing is hardcoded."""
import os
from dotenv import load_dotenv

# Resolve .env to the project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

class ConfigReader:
    @staticmethod
    def get(key: str, default: str = None) -> str:
        value = os.getenv(key, default)
        if value is None:
            raise KeyError(f"Missing required setting '{key}' in .env")
        return value.strip()

    @staticmethod
    def base_url() -> str:
        return ConfigReader.get("BASE_URL")

    @staticmethod
    def browser() -> str:
        return ConfigReader.get("BROWSER", "chrome").lower()

    @staticmethod
    def login_page_title() -> str:
        return ConfigReader.get("LOGIN_PAGE_TITLE")

    @staticmethod
    def manager_home_title() -> str:
        return ConfigReader.get("MANAGER_HOME_TITLE")
