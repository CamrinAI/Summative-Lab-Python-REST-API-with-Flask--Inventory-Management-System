from flask import Flask, jsonify, request, abort
from src.inventory import Inventory
from src.external_api import fetch_product_details

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

inventory = Inventory()

@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory.get_all())

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id: int):
    item = inventory.get(item_id)
    if not item:
        abort(404, description="Item not found")
    return jsonify(item)

@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json(force=True, silent=True) or {}
    required = ["name", "price", "stock"]
    if not all(k in data for k in required):
        abort(400, description="Missing required fields: name, price, stock")
    item = inventory.add(data["name"], float(data["price"]), int(data["stock"]))
    return jsonify(item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id: int):
    data = request.get_json(force=True, silent=True) or {}
    try:
        item = inventory.update(item_id, name=data.get("name"), price=data.get("price"), stock=data.get("stock"))
    except ValueError as e:
        abort(400, description=str(e))
    if not item:
        abort(404, description="Item not found")
    return jsonify(item)

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id: int):
    deleted = inventory.delete(item_id)
    if not deleted:
        abort(404, description="Item not found")
    return jsonify({"deleted": True})

@app.route("/inventory/search", methods=["GET"]) 
def search_external():
    barcode = request.args.get("barcode")
    name = request.args.get("name")
    if not barcode and not name:
        abort(400, description="Provide 'barcode' or 'name'")
    try:
        details = fetch_product_details(barcode=barcode, name=name)
    except Exception as e:
        abort(502, description=f"External API error: {e}")
    return jsonify(details or {})

@app.errorhandler(400)
def handle_400(err):
    return jsonify(error=str(err)), 400

@app.errorhandler(404)
def handle_404(err):
    return jsonify(error=str(err)), 404

@app.errorhandler(502)
def handle_502(err):
    return jsonify(error=str(err)), 502

if __name__ == "__main__":
    app.run(debug=True)
