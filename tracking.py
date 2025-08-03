from flask import Flask, request, jsonify
import json

app = Flask(__name__)


def load_orders():
    """Take the incoming order file and convert it to a python data structure"""
    with open("orders.json", "r") as f:
        return json.load(f)


def save_orders(orders):
    """Save the python data structure back into a json file"""
    with open("orders.json", "w") as f:
        json.dump(orders, f, indent=4, sort_keys=True)


@app.route("/add_order", methods=["POST"])
def add_order():
    order = request.get_json()
    orders = load_orders()
    orders.append(order)
    save_orders(orders)
    return "order saved"


@app.route("/track_order/<order_id>")
def track_order(order_id):
    orders = load_orders()
    for order in orders:
        if order["orderId"] == order_id:
            return jsonify(order)
    return jsonify({"error": "Incorrect Order ID"})


if __name__ == "__main__":
    app.run(port=4000)
