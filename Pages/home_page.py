from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self._verify_page()

    def _verify_page(self):
        """
        Site autotest.
        """
        return

    def wait_for_element(self, locator, timeout = 10):
        """
        Wait for an element to be visible.
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_for_all_elements(self,locator, timeout = 10):
        """
        Wait for elements to be visible.
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_all_elements_located(locator))

    def wait_for_element_to_be_clickable(self, locator, timeout = 10):
        """
        Wait for an element to be clickable.
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))