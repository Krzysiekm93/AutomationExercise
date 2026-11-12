from pages.home_page import HomePage
from pages.products_page import ProductsPage
def test_verify_products(driver):
    home_page = HomePage(driver)
    home_page.click_consent()
    home_page.click_products()
    assert driver.current_url.endswith('/products')

    products_page = ProductsPage(driver)

    expected_products = [
        "Blue Top",
        "Men Tshirt",
        "Sleeveless Dress",
    ]

    assert products_page.are_products_present(expected_products)