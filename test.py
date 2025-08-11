BASE_URL = "http://127.0.0.1:4000"

order1 = {"orderId": "7", "items": [1, 3], "status": "Order Received"}
r = requests.post(f"{BASE_URL}/add_order", json=order1)

order2 = {"orderId": "9", "items": [1, 3, 5], "status": "Order Is Being Prepared"}
r = requests.post(f"{BASE_URL}/add_order", json=order2)

order3 = {"orderId": "11", "items": [3, 7], "status": "Order Is Out for Delivery"}
r = requests.post(f"{BASE_URL}/add_order", json=order3)

for order_id in ["7", "9", "11"]:
    r = requests.get(f"{BASE_URL}/track_order/{order_id}")
    print(r.json())
