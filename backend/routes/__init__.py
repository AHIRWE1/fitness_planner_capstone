from flask import Blueprint, request, jsonify
from backend.models import create_user, get_users

user_routes = Blueprint("user_routes", __name__)

@user_routes.route("/", methods=["GET"])
def list_users():
    return jsonify(get_users())

@user_routes.route("/", methods=["POST"])
def add_user():
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify({"error": "Name and email are required"}), 400
    
    try:
        create_user(name, email)
        return jsonify({"message": "User created successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400
