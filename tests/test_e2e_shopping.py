from config import DEFAULT_PRODUCT_ID
from steps.shopping_steps import ShoppingSteps
from api.demoblaze_client import DemoBlazeClient


def test_add_to_cart_success():
    """測試案例：驗證商品成功加入購物車"""
    steps = ShoppingSteps()
    # 執行業務流程
    response = steps.add_product_to_cart_flow("wonyoung2", "123456", DEFAULT_PRODUCT_ID)

    # 斷言 (Assert)：確認 API 狀態碼為 200 OK
    assert response.status_code == 200
    c = steps.client.view_cart()
    print(c.text)
    return response


def test_delete_item_from_cart_success():
    """測試案例：驗證商品成功刪除"""
    steps = ShoppingSteps()
    response = steps.delete_product_from_cart_flow("wonyoung1", "123456",prod_id=1)

    assert response.status_code == 200
    return response


# demo




client = DemoBlazeClient()

#註冊
#c= client.signup("wonyoung2","123456")
#print(c.text)

#自動登入購買
#a = test_add_to_cart_success()
#print(a.text)


#自動刪除商品
#d = test_delete_item_from_cart_success()
#print(d.text)
# 從裡面抓出特定的欄位來檢查
#print("商品名稱:", data.get("title"))
#print("商品價格:", data.get("price"))



