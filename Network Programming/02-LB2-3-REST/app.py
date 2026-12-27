from flask import Flask, jsonify, request, abort
from flask_httpauth import HTTPBasicAuth

app = Flask(__name__)
auth = HTTPBasicAuth()
users = {
    "admin": "1111"
}


@auth.verify_password
def verify_password(username, password):
    if username in users and users[username] == password:
        return username
    return None
items = {
    1: {"id": 1, "name": "Laptop", "price": 1200.00, "color": "silver", "size": "15-inch"},
    2: {"id": 2, "name": "Mouse", "price": 25.50, "color": "black", "size": "compact"},
}
@auth.error_handler
def unauthorized():
    return jsonify({"error": "Unauthorized access"}), 401


@app.errorhandler(400)
def bad_request(e):
    return jsonify({"error": e.description}), 400


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": e.description}), 404


@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({"error": "Method not allowed"}), 405


def get_json_or_400():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400, description="Request body must be a JSON object")
    return data


def validate(data, partial=False):
    if not partial and "name" not in data:
        abort(400, description="Field 'name' is required")
    if "name" in data and not isinstance(data["name"], str):
        abort(400, description="'name' must be a string")
    if "price" in data and (isinstance(data["price"], bool)
                            or not isinstance(data["price"], (int, float))
                            or data["price"] < 0):
        abort(400, description="'price' must be a non-negative number")
    for field in ("color", "size"):
        if field in data and not isinstance(data[field], str):
            abort(400, description=f"'{field}' must be a string")
@app.route('/items', methods=['GET'])
@auth.login_required
def get_items():
    return jsonify({"items": list(items.values())}), 200


@app.route('/items', methods=['POST'])
@auth.login_required
def create_item():
    data = get_json_or_400()
    validate(data)
    new_id = data.get("id", max(items, default=0) + 1)
    if isinstance(new_id, bool) or not isinstance(new_id, int):
        abort(400, description="'id' must be an integer")
    if new_id in items:
        abort(400, description=f"Item with id {new_id} already exists")

    item = {
        "id": new_id,
        "name": data["name"],
        "price": data.get("price", 0.0),
        "color": data.get("color", "unknown"),
        "size": data.get("size", "standard"),
    }
    items[new_id] = item
    return jsonify({"item": item}), 201
@app.route('/items/<int:item_id>', methods=['GET'])
@auth.login_required
def get_item(item_id):
    item = items.get(item_id)
    if item is None:
        abort(404, description=f"Item with id {item_id} not found")
    return jsonify({"item": item}), 200


@app.route('/items/<int:item_id>', methods=['PUT'])
@auth.login_required
def update_item(item_id):
    item = items.get(item_id)
    if item is None:
        abort(404, description=f"Item with id {item_id} not found")
    data = get_json_or_400()
    validate(data, partial=True)

    for field in ("name", "price", "color", "size"):
        if field in data:
            item[field] = data[field]
    return jsonify({"item": item}), 200


@app.route('/items/<int:item_id>', methods=['DELETE'])
@auth.login_required
def delete_item(item_id):
    if item_id not in items:
        abort(404, description=f"Item with id {item_id} not found")
    del items[item_id]
    return jsonify({"result": True, "message": f"Item {item_id} deleted successfully"}), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)
