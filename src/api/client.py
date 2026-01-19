import requests

class ProductAPI:
    BASE_URL = "https://dummyjson.com"

    def get_products(self):
        return requests.get(f"{self.BASE_URL}/products")
