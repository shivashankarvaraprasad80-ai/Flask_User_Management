
from flask import Flask, jsonify, request

# Initialize Flask application
app = Flask(__name__)

# In-memory user database
users = {
    1: {
        "id": 1,
        "name": "Shiva",
        "email": "shiva@example.com"
    },
    2: {
        "id": 2,
        "name": "Rahul",
        "email": "rahul@example.com"
    }
}

# Generate unique user IDs
next_id = max(users.keys(), default=0) + 1


# HOME ROUTE
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to User Management API",
        "status": "API is running"
    }), 200


# GET ALL USERS
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(list(users.values())), 200


# GET USER BY ID
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):

    if user_id not in users:
        return jsonify({
            "error": "User not found"
        }), 404

    return jsonify(users[user_id]), 200


# CREATE A NEW USER
@app.route("/users", methods=["POST"])
def create_user():
    global next_id

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must contain valid JSON"
        }), 400

    name = data.get("name")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "error": "Name is required"
        }), 400

    if not isinstance(email, str) or not email.strip():
        return jsonify({
            "error": "Email is required"
        }), 400

    user = {
        "id": next_id,
        "name": name.strip(),
        "email": email.strip()
    }

    users[next_id] = user
    next_id += 1

    return jsonify({
        "message": "User created successfully",
        "user": user
    }), 201


# UPDATE AN EXISTING USER
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    if user_id not in users:
        return jsonify({
            "error": "User not found"
        }), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must contain valid JSON"
        }), 400

    name = data.get("name")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "error": "Valid name is required"
        }), 400

    if not isinstance(email, str) or not email.strip():
        return jsonify({
            "error": "Valid email is required"
        }), 400

    users[user_id]["name"] = name.strip()
    users[user_id]["email"] = email.strip()

    return jsonify({
        "message": "User updated successfully",
        "user": users[user_id]
    }), 200


# DELETE A USER
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):

    if user_id not in users:
        return jsonify({
            "error": "User not found"
        }), 404

    deleted_user = users.pop(user_id)

    return jsonify({
        "message": "User deleted successfully",
        "user": deleted_user
    }), 200


# RUN FLASK APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
