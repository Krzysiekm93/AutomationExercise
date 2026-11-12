from time import sleep

from test_data.login_data import RegistrationDataGenerator
from pages.home_page import HomePage
from pages.signup_page import SignupPage
from pages.login_page import LoginPage
def test_successful_signup(driver):
    # Arrange
    reg_data = RegistrationDataGenerator()
    home_page = HomePage(driver)
    home_page.click_consent()
    home_page.click_login()
    signup_page = SignupPage(driver)
    # Act
    login_page = LoginPage(driver)
    login_page.enter_username(reg_data.USERNAME)
    login_page.enter_email(reg_data.EMAIL)
    login_page.click_signup()

    signup_page.pick_gender()
    signup_page.enter_password(reg_data.PASSWORD)
    signup_page.select_random_day()
    signup_page.select_random_month()
    signup_page.select_random_year()
    signup_page.enter_firstname(reg_data.FIRST_NAME)
    signup_page.enter_lastname(reg_data.LAST_NAME)
    signup_page.enter_address(reg_data.ADDRESS)
    signup_page.select_random_country()
    signup_page.enter_state(reg_data.STATE)
    signup_page.enter_city(reg_data.CITY)
    signup_page.enter_zipcode(reg_data.POSTAL_CODE)
    signup_page.enter_mobile_number(reg_data.PHONE)
    signup_page.click_create_account()
    assert driver.current_url.endswith("/account_created")
    signup_page.click_continue()

    assert driver.current_url == "https://automationexercise.com/"