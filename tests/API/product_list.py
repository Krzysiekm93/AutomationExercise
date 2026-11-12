import requests


def test_get_products_list():
    response = requests.get(
        "https://automationexercise.com/api/productsList",
        timeout=10,
    )

    assert response.status_code == 200

    body = response.json()

    assert body["responseCode"] == 200
    assert isinstance(body["products"], list)
    assert len(body["products"]) > 0
    assert "id" in body["products"][0]
    assert "name" in body["products"][0]
    assert "price" in body["products"][0]