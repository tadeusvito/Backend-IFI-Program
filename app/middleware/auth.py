from functools import wraps
from flask import g, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.user import User


def get_current_user():
    user_id = get_jwt_identity()
    if user_id:
        return User.query.get(int(user_id))
    return None


def require_user(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        user = get_current_user()
        if not user:
            return jsonify({"message": "User not found"}), 404
        g.current_user = user
        return fn(*args, **kwargs)
    return wrapper


def require_admin(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        user = get_current_user()
        if not user:
            return jsonify({"message": "User not found"}), 404
        if user.role != 'admin':
            return jsonify({"message": "Admin access required"}), 403
        g.current_user = user
        return fn(*args, **kwargs)
    return wrapper