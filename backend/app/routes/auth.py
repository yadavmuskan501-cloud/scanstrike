from flask import Blueprint, request, jsonify
from ..utils.auth import generate_token
import bcrypt
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db     = client["scanstrike"]
users  = db["users"]

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/auth/register', methods=['POST'])
def register():
    data     = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    role     = data.get('role', 'analyst')  # admin | analyst | viewer

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    if users.find_one({"username": username}):
        return jsonify({"error": "User already exists"}), 409

    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    users.insert_one({
        "username": username,
        "password": hashed.decode('utf-8'),
        "role":     role
    })

    return jsonify({"message": f"User {username} created", "role": role}), 201


@auth_bp.route('/auth/login', methods=['POST'])
def login():
    data     = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()

    user = users.find_one({"username": username})
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    if not bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
        return jsonify({"error": "Invalid credentials"}), 401

    token = generate_token(str(user['_id']), user['role'])
    return jsonify({
        "token":    token,
        "username": username,
        "role":     user['role']
    })


@auth_bp.route('/auth/me', methods=['GET'])
def me():
    from ..utils.auth import token_required
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    if not token:
        return jsonify({"error": "Token missing"}), 401
    import jwt, os
    try:
        data = jwt.decode(token, os.getenv("SECRET_KEY"), algorithms=["HS256"])
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 401