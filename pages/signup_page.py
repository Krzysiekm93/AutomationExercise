import random
from pages.home_page import HomePage
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import Select


class Locators:
    """
    Locators for elements on Signup Page Object.
    """
    GENDER_MR = (By.ID, 'id_gender1')
    GENDER_MRS = (By.ID, 'id_gender2')
    PASSWORD = (By.ID, 'password')
    DAYS = (By.ID, 'days')
    MONTHS = (By.ID, 'months')
    YEARS = (By.ID, 'years')
    FIRSTNAME = (By.ID, 'first_name')
    LASTNAME = (By.ID, 'last_name')
    ADDRESS = (By.ID, 'address1')
    COUNTRY = (By.ID, 'country')
    STATE = (By.ID, 'state')
    CITY = (By.ID, 'city')
    ZIPCODE = (By.ID, 'zipcode')
    MOBILENUMBER = (By.ID, 'mobile_number')
    AD_IFRAME = (By.CSS_SELECTOR, "iframe[title='Advertisement']")
    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "button[data-qa='create-account']")

    CONTINUE = (By.CSS_SELECTOR, "[data-qa='continue-button']")


class SignupPage(HomePage):
    """
    Page object for SauceDemo signup screen.
    """

    def generate_gender(self):
        gender = [Locators.GENDER_MR, Locators.GENDER_MRS]
        return gender[random.randint(0, 1)]

    def pick_gender(self):
        return self.wait_for_element_to_be_clickable(self.generate_gender()).click()

    def enter_password(self, password):
        return self.wait_for_element(Locators.PASSWORD).send_keys(password)

    def select_random_day(self):
        days_select = self.wait_for_element_to_be_clickable(Locators.DAYS)
        day = random.randint(1, 31)

        Select(days_select).select_by_value(str(day))
        return day

    def select_random_month(self):
        months_select = self.wait_for_element_to_be_clickable(Locators.MONTHS)
        month = random.randint(1, 12)

        Select(months_select).select_by_value(str(month))
        return month

    def select_random_year(self):
        years_select = self.wait_for_element_to_be_clickable(Locators.YEARS)
        year = random.randint(1900, 2023)

        Select(years_select).select_by_value(str(year))
        return year

    def enter_firstname(self, firstname):
        return self.wait_for_element(Locators.FIRSTNAME).send_keys(firstname)

    def enter_lastname(self, lastname):
        return self.wait_for_element(Locators.LASTNAME).send_keys(lastname)

    def select_random_country(self):
        country_dropdown = self.wait_for_element_to_be_clickable(Locators.COUNTRY)

        country_select = Select(country_dropdown)
        country = random.choice(country_select.options)

        country_select.select_by_value(country.get_attribute("value"))

        return country.text

    def enter_address(self, address):
        return self.wait_for_element(Locators.ADDRESS).send_keys(address)

    def enter_state(self, state):
        return self.wait_for_element(Locators.STATE).send_keys(state)

    def enter_city(self, city):
        return self.wait_for_element(Locators.CITY).send_keys(city)

    def enter_zipcode(self, zipcode):
        return self.wait_for_element(Locators.ZIPCODE).send_keys(zipcode)

    def enter_mobile_number(self, mobile_number):
        return self.wait_for_element(Locators.MOBILENUMBER).send_keys(mobile_number)

    def hide_ads(self):
        try:
            self.wait_for_element(Locators.AD_IFRAME, timeout=3)
            self.driver.execute_script(
                """
                document.querySelectorAll(
                    "iframe[title='Advertisement'], [id^='aswift_']"
                ).forEach(function (ad) {
                    ad.style.setProperty("display", "none", "important");
                });
                """
            )
        except TimeoutException:
            pass

    def click_create_account(self):
        self.hide_ads()
        button = self.wait_for_element_to_be_clickable(
            Locators.CREATE_ACCOUNT_BUTTON
        )
        self.driver.execute_script("arguments[0].click();", button)

    def click_continue(self):
        self.wait_for_element_to_be_clickable(Locators.CONTINUE).click()