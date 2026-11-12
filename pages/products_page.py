from selenium.webdriver.common.by import By
from pages.home_page import HomePage


class Locators:
    PRODUCTS_SECTION = (By.CSS_SELECTOR, "div.features_items")
    PRODUCT_CARDS = (
        By.CSS_SELECTOR,
        "div.features_items div.product-image-wrapper"
    )
    PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        "div.features_items .productinfo p"
    )

class ProductsPage(HomePage):

    def get_product_names(self):
        product_elements = self.wait_for_all_elements(
            Locators.PRODUCT_NAMES
        )

        product_names = []

        for product in product_elements:
            product_name = product.text.strip()

            if product_name:
                product_names.append(product_name)

        return product_names

    def are_products_present(self, expected_products):
        actual_products = self.get_product_names()

        return all(
            product in actual_products
            for product in expected_products
        )