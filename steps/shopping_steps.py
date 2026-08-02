import uuid
from api.demoblaze_client import DemoBlazeClient



class ShoppingSteps:
    def __init__(self):
        self.client = DemoBlazeClient()
        # 模擬前端隨機產生 Session/Cookie ID
        self.cookie_id = str(uuid.uuid4())[:8]

    def add_product_to_cart_flow(self, prod_id: int):
        """購物流程：1. 瀏覽商品 -> 2. 加入購物車"""

        # 步驟 1: 瀏覽商品
        view_res = self.client.view_product(prod_id)
        assert view_res.status_code == 200, "瀏覽商品失敗"

        # 步驟 2: 加入購物車
        cart_res =  self.client.add_to_cart(prod_id, self.cookie_id)
        assert cart_res.status_code == 200, "加入購物車失敗"
        return cart_res


