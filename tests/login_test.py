from time import sleep

from test_data.login_data import RegistrationDataGenerator
from pages.home_page import HomePage
from pages.login_page import LoginPage

def test_successful_signup_start(driver):

    home_page = HomePage(driver)
    home_page.click_consent()
    home_page.click_login()

    reg_data = RegistrationDataGenerator()

    login_page = LoginPage(driver)
    login_page.enter_username(reg_data.USERNAME)
    login_page.enter_email(reg_data.EMAIL)
    login_page.click_signup()

    # WebDriverWait(driver, 10).until(
    #     EC.url_contains("/signup")
    # )
    sleep(5)
    assert driver.current_url.endswith("/signup")
