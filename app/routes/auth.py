from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token

from app.models.user import User
from app.extensions import db
from app.schemas.user_schema import UserRegisterSchema

auth_bp = Blueprint("auth", __name__)
schema = UserRegisterSchema()


@auth_bp.route("/register", methods=["POST"])
def register():
    data = schema.load(request.json)

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"message": "Email already registered"}), 400

    user = User(
        username=data["username"],
        email=data["email"],
        password_hash=generate_password_hash(data["password"]),
        role=data.get("role", "user")  # Default to 'user' if not specified
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    print("LOGIN DATA:", data)

    user = User.query.filter_by(email=data.get("email")).first()
    print("USER FROM DB:", user)

    if not user:
        return jsonify({"message": "User not found"}), 401

    if not check_password_hash(user.password_hash, data.get("password")):
        return jsonify({"message": "Password incorrect"}), 401

    token = create_access_token(identity=str(user.id))
    return jsonify({"access_token": token})
