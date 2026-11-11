from faker import Faker


class RegistrationDataGenerator:
    """
    Generate fake registration data for checkout form tests.
    """

    def __init__(self):
        self.__fake = Faker("pl_PL")
        self.FIRST_NAME = self.__fake.first_name()
        self.LAST_NAME = self.__fake.last_name()
        self.ADDRESS = self.__fake.address()
        self.POSTAL_CODE = self.__fake.postalcode()
        self.EMAIL = self.__fake.email()
        self.PASSWORD = self.__fake.password()
        self.PHONE = self.__fake.phone_number()
        self.STATE = self.__fake.administrative_unit()
        self.CITY = self.__fake.city()
        self.USERNAME = self.__fake.user_name()