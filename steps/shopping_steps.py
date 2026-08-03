import uuid
from api.demoblaze_client import DemoBlazeClient



class ShoppingSteps:
    def __init__(self):
        self.client = DemoBlazeClient()
        # 模擬前端隨機產生 Session/Cookie ID
        #self.cookie_id = str(uuid.uuid4())[:8]

    def add_product_to_cart_flow(self, username, password, prod_id: int):
        """購物流程：1. 會員登入 -> 2. 瀏覽商品 -> 3. 加入購物車"""

        # 步驟 1: 會員登入
        l = self.client.login(username, password)
        assert l.status_code == 200, "登入失敗"

        # 步驟 2: 瀏覽商品
        view_res = self.client.view_product(prod_id)
        assert view_res.status_code == 200, "瀏覽商品失敗"

        # 步驟 3: 加入購物車
        cart_res =  self.client.add_to_cart(prod_id)
        assert cart_res.status_code == 200, "加入購物車失敗"
        return cart_res

    def delete_product_from_cart_flow(self, username, password,prod_id: int):
        """購物流程：1. 會員登入 -> 2. 先把商品加進購物車 -> 3. 查看購物車商品 -> 4. 刪除商品"""

        # 步驟 1: 會員登入
        l = self.client.login(username, password)
        assert l.status_code == 200, "登入失敗"

        # 步驟1.5: 【關鍵補上】先瀏覽商品，讓後端建立 Session 狀態
        view_prod_res = self.client.view_product(prod_id)
        assert view_prod_res.status_code == 200, "瀏覽商品失敗"

        # 步驟 2: 先把商品加進購物車（確保購物車內有東西可刪）
        add_res = self.client.add_to_cart(prod_id)
        assert add_res.status_code == 200, "加入購物車失敗"

        # 步驟 3: 查看購物車商品
        view_res = self.client.view_cart()
        assert view_res.status_code == 200, "瀏覽購物車失敗"

        # 步驟 4: 刪除購物車的商品
        data = view_res.json()
        # 確保容錯：如果回傳的是字典，就抓 "Items"；如果直接是清單就用它
        items = data.get("Items", data) if isinstance(data, dict) else data

        if not items:
            raise Exception("購物車還是空的！")
        # 假設我們要刪除購物車裡的第一個品項的 id
        item_id = items[0]["id"]
        cart_res =  self.client.delete_item(item_id)

        assert cart_res.status_code == 200, "刪除商品失敗"
        return cart_res
