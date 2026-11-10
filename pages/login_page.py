from pages.home_page import HomePage
from selenium.webdriver.common.by import By

class Locators:
    """
    Locators for elements on Login Page Object.
    """
    USERNAME = (By.NAME, 'name')
    EMAIL = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
    SIGNUP = (By.CSS_SELECTOR, "button[data-qa='signup-button']")

class LoginPage(HomePage):
    """
    Page object for SauceDemo login screen.
    """

    def enter_username(self, username):
        """
        Enter `username` to sign up.
        """
        self.wait_for_element(Locators.USERNAME).send_keys(username)

    def enter_email(self, email):
        """
        Enter `email` to sign up.
        """
        self.wait_for_element(Locators.EMAIL).send_keys(email)

    def click_signup(self):
        """
        Click the `Signup` button to submit credentials.
        """
        self.wait_for_element_to_be_clickable(Locators.SIGNUP).click()