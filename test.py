import requests

order1 = {"orderId": "7", "items": [1, 3], "status": "Order Received"}
r = requests.post("http://127.0.0.1:4000/add_order", json=order1)

order2 = {"orderId": "9", "items": [1, 3, 5], "status": "Order Is Being Prepared"}
r = requests.post("http://127.0.0.1:4000/add_order", json=order2)

order3 = {"orderId": "11", "items": [3, 7], "status": "Order Is Out for Delivery"}
r = requests.post("http://127.0.0.1:4000/add_order", json=order3)

r = requests.get("http://127.0.0.1:4000/track_order/7")
print(r.json())

r = requests.get("http://127.0.0.1:4000/track_order/9")
print(r.json())

r = requests.get("http://127.0.0.1:4000/track_order/11")
print(r.json())
