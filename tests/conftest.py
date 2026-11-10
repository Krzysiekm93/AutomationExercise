import pytest
from selenium import webdriver

@pytest.fixture(scope="session")
def base_url():
    """
    Provide base application URL for UI tests.
    """
    return "https://automationexercise.com/"

@pytest.fixture
def driver(base_url):
    """
    Fixture tworząca i konfigurująca instancję WebDrivera przed testem,
    a następnie zamykająca ją po zakończeniu testu.
    """
    drv = webdriver.Chrome()
    drv.maximize_window()
    drv.get(base_url)
    yield drv
    drv.quit()