from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Locators:
    """
    Locators for elements in HomePage object
    """
    SIGNUP_LOGIN = (By.LINK_TEXT, 'Signup / Login')
    CONSENT = (By.CLASS_NAME, 'fc-button-label')
    PRODUCTS = (By.CSS_SELECTOR, "a[href='/products']")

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

    def click_consent(self):
        """
        Clicks on consent to proceed further
        """
        self.wait_for_element_to_be_clickable(Locators.CONSENT).click()

    def click_products(self):
        """
        Clicks on Products link
        """
        self.wait_for_element_to_be_clickable(Locators.PRODUCTS).click()

    def click_login(self):
        """
        Clicks on Signup/Login link
        """
        self.wait_for_element_to_be_clickable(Locators.SIGNUP_LOGIN).click()