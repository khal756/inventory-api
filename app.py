from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# 🇰🇪 Simple Kenyan food inventory
inventory = [
    {"id": 1, "name": "Ugali", "price": 50},
    {"id": 2, "name": "Chapati", "price": 30},
    {"id": 3, "name": "Githeri", "price": 40}
]

# -------------------------
# HOME ROUTE
# -------------------------
@app.route('/')
def home():
    return "Inventory API is running 🇰🇪"


# -------------------------
# GET ALL ITEMS
# -------------------------
@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(inventory)


# -------------------------
# GET ONE ITEM
# -------------------------
@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item)
    return {"error": "Item not found"}, 404


# -------------------------
# CREATE ITEM
# -------------------------
@app.route('/items', methods=['POST'])
def add_item():
    data = request.json

    new_item = {
        "id": len(inventory) + 1,
        "name": data["name"],
        "price": data["price"]
    }

    inventory.append(new_item)
    return jsonify(new_item), 201


# -------------------------
# UPDATE ITEM
# -------------------------
@app.route('/items/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    data = request.json

    for item in inventory:
        if item["id"] == item_id:
            item.update(data)
            return jsonify(item)

    return {"error": "Item not found"}, 404


# -------------------------
# DELETE ITEM
# -------------------------
@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            return {"message": "Deleted"}

    return {"error": "Item not found"}, 404


# -------------------------
# EXTERNAL API 
# -------------------------
@app.route('/fetch/<barcode>')
def fetch_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        res = requests.get(url, headers=headers, timeout=10)

        if res.status_code != 200:
            return {
                "error": "External API failed",
                "status": res.status_code
            }

        data = res.json()

        if data.get("status") == 1:
            product = data.get("product", {})
            return {
                "name": product.get("product_name", "Unknown"),
                "brand": product.get("brands", "Unknown"),
                "category": product.get("categories", "Unknown")
            }

        return {"error": "Product not found"}

    except Exception as e:
        return {"error": "Network error", "details": str(e)}

# -------------------------
# RUN APP
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)