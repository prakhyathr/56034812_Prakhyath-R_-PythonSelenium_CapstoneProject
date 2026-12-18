import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utils.config_reader import ConfigReader

SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=None,
                     help="chrome or edge (defaults to BROWSER in .env)")


@pytest.fixture(scope="function")
def driver(request):
    browser = (request.config.getoption("--browser") or ConfigReader.browser()).lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        drv = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--start-maximized")
        drv = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=options)
    else:
        raise ValueError(f"Unsupported browser '{browser}'. Use 'chrome' or 'edge'.")

    request.node.driver = drv 
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        drv = getattr(item, "driver", None)
        if drv is not None:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            status = "PASSED" if report.passed else "FAILED"
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(SCREENSHOT_DIR, f"{item.name}_{status}_{timestamp}.png")
            try:
                drv.save_screenshot(path)
                print(f"\nScreenshot saved: {path}")
            except Exception as exc: 
                print(f"\nCould not save screenshot: {exc}")
