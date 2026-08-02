from config import DEFAULT_PRODUCT_ID
from steps.shopping_steps import ShoppingSteps
from api.demoblaze_client import DemoBlazeClient


def test_add_to_cart_success():
    """測試案例：驗證商品成功加入購物車"""
    steps = ShoppingSteps()

    # 執行業務流程
    response = steps.add_product_to_cart_flow(DEFAULT_PRODUCT_ID)

    # 斷言 (Assert)：確認 API 狀態碼為 200 OK
    assert response.status_code == 200
    return response

# demo

a = test_add_to_cart_success()
print(a)

client = DemoBlazeClient()
r = client.view_product()
# 檢查API是否成功回應
print(r)

# 把回應轉成字典
data = r.json()

# 從裡面抓出特定的欄位來檢查
print("商品名稱:", data.get("title"))
print("商品價格:", data.get("price"))



