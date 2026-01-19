from api.client import ProductAPI
import requests
def test_get_products_api():
    api = ProductAPI()
    response = api.get_products()

    assert response.status_code == 200
    assert "products" in response.json()
def test_invalid_products_endpoint():
    response = requests.get("https://dummyjson.com/invalid")

    assert response.status_code == 404
