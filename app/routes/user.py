from flask import Blueprint, jsonify, request, g
from flask_jwt_extended import jwt_required
from werkzeug.security import generate_password_hash
from app.middleware.auth import require_user, require_admin
from app.models.user import User
from app.extensions import db

user_bp = Blueprint("user", __name__)

# ======================
# GET ALL USERS (Admin only)
# ======================
@user_bp.route("/users", methods=["GET"])
@require_admin
def get_users():
    users = User.query.all()
    return jsonify([
        {
            "id": u.id,
            "username": u.username,
            "email": u.email,
            "role": u.role
        }
        for u in users
    ])

# ======================
# GET USER BY ID (Admin only)
# ======================
@user_bp.route("/users/<int:user_id>", methods=["GET"])
@require_admin
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role
    })

# ======================
# UPDATE USER (Admin only)
# ======================
@user_bp.route("/users/<int:user_id>", methods=["PUT"])
@require_admin
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.json

    user.username = data.get("username", user.username)
    user.email = data.get("email", user.email)
    
    # Allow admin to change user role
    if "role" in data:
        user.role = data["role"]

    if data.get("password"):
        user.password_hash = generate_password_hash(data["password"])

    db.session.commit()
    return jsonify({"message": "User updated successfully"})

# ======================
# DELETE USER (Admin only)
# ======================
@user_bp.route("/users/<int:user_id>", methods=["DELETE"])
@require_admin
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted successfully"})