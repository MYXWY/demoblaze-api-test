import requests
import uuid
import base64
from config import BASE_URL
from config import DEFAULT_PRODUCT_ID

class DemoBlazeClient:

    def __init__(self):
        self.session = requests.Session()
        self.p_id = None

    def signup(self, username, password):
        url =  f"{BASE_URL}/signup"
        # 自動在內部將密碼轉成 Base64
        encoded_password = base64.b64encode(password.encode("utf-8")).decode("utf-8")
        payload = {"username": username,
                  "password": encoded_password}
        response = self.session.post(url, json=payload)
        return response

    def login(self, username, password):
        url = f"{BASE_URL}/login"
        # 自動在內部將密碼轉成 Base64
        encoded_password = base64.b64encode(password.encode("utf-8")).decode("utf-8")
        payload = {"username": username,
                  "password": encoded_password}
        response = self.session.post(url, json=payload)
        if response.status_code == 200:
            text = response.text.strip()
            if "Auth_token:" in text:
                # 用冒號切開，拿後面那段亂碼
                self.token = text.split("Auth_token:")[1].strip().strip('"')
            else:
                self.token = text.strip('"')
        return response

    def view_product(self, prod_id= None):
        """瀏覽商品細節 API"""
        if prod_id is None:
            prod_id = DEFAULT_PRODUCT_ID
        url = f"{BASE_URL}/view"
        payload = {"id": prod_id}
        response = self.session.post(url, json=payload)
        return response

    def add_to_cart(self, prod_id: int):
        """將商品加入購物車 API"""
        url = f"{BASE_URL}/addtocart"
        print(f"TOKEN: {self.token}")
        self.p_id = str(uuid.uuid4())
        payload = {
            "id": self.p_id ,  # 必須是一個隨機 UUID 字串
            "cookie": self.token,  # 帶入剛剛成功解析的乾淨 Token
            "prod_id": str(prod_id),
            "flag": True
        }
        response = self.session.post(url, json=payload)
        print("加入購物車結果:", response.text)
        return response

    def view_cart(self):
        """檢視購物車 API"""
        url = f"{BASE_URL}/viewcart"
        payload= {"cookie": self.token,
                  "flag": True
                  }
        response = self.session.post(url, json=payload)
        print(response.text)
        return response


    def delete_item(self, item_id: str):
        """刪除購物車內的指定商品 API"""
        url= f"{BASE_URL}/deleteitem"
        payload= {"id": item_id}
        response = self.session.post(url, json=payload)
        return response


#目前只能手動刪
D = DemoBlazeClient()
D.login('Aa123123', 'Aa123123')
D.add_to_cart(1)
D.view_cart()
D.delete_item("84c8c198-888e-4885-9a70-61b5a0cdbdf3")
D.view_cart()

