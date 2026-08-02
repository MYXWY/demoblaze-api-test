import requests
from config import BASE_URL
from config import DEFAULT_PRODUCT_ID

class DemoBlazeClient:

    def __init__(self):
        self.session = requests.Session()

    def view_product(self, prod_id= None):
        """瀏覽商品細節 API"""
        if prod_id is None:
            prod_id = DEFAULT_PRODUCT_ID

        url = f"{BASE_URL}/view"
        payload = {"id": prod_id}
        return self.session.post(url, json=payload)

    def add_to_cart(self, prod_id: int, cookie_id: str):
        """將商品加入購物車 API"""
        url = f"{BASE_URL}/addtocart"
        payload = {
            "id": "1314",
            "prod_id": prod_id,
            "cookie": cookie_id,
            "flag": True
        }
        return self.session.post(url, json=payload)




