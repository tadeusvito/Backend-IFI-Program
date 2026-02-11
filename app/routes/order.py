from flask import Blueprint, request, jsonify, g
from app.middleware.auth import require_user, require_admin

from app.models.order import Order
from app.models.product import Product
from app.models.user import User
from app.extensions import db
from app.schemas.order_schema import OrderSchema

order_bp = Blueprint("order", __name__)
schema = OrderSchema()

# ======================
# CREATE ORDER (User only)
# ======================
@order_bp.route("/orders", methods=["POST"])
@require_user
def create_order():
    # Prevent admin from creating orders
    if g.current_user.role == 'admin':
        return jsonify({"message": "Admins cannot create orders"}), 403
    
    data = schema.load(request.json)
    user_id = g.current_user.id

    product = Product.query.get(data["product_id"])
    if not product:
        return jsonify({"message": "Product not found"}), 404

    if product.stock < data["quantity"]:
        return jsonify({"message": "Insufficient stock"}), 400

    total_price = product.price * data["quantity"]

    order = Order(
        user_id=user_id,
        product_id=product.id,
        quantity=data["quantity"],
        total_price=total_price
    )

    product.stock -= data["quantity"]

    db.session.add(order)
    db.session.commit()

    return jsonify({"message": "Order created"}), 201


# ======================
# GET ALL ORDERS (User: own orders)
# ======================
@order_bp.route("/orders", methods=["GET"])
@require_user
def get_orders():
    # Users can only see their own orders
    if g.current_user.role == 'admin':
        return jsonify({"message": "Use /admin/orders to view all orders"}), 403
    
    orders = Order.query.filter_by(user_id=g.current_user.id).all()

    return jsonify([
        {
            "id": o.id,
            "product_id": o.product_id,
            "quantity": o.quantity,
            "total_price": o.total_price
        }
        for o in orders
    ]), 200


# ======================
# GET ORDER BY ID (User only)
# ======================
@order_bp.route("/orders/<int:order_id>", methods=["GET"])
@require_user
def get_order(order_id):
    # Prevent admin from accessing this endpoint
    if g.current_user.role == 'admin':
        return jsonify({"message": "Use /admin/orders to view all orders"}), 403
    
    order = Order.query.filter_by(id=order_id, user_id=g.current_user.id).first()

    if not order:
        return jsonify({"message": "Order not found"}), 404

    return jsonify({
        "id": order.id,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "total_price": order.total_price
    }), 200


# ======================
# UPDATE ORDER (User only - quantity)
# ======================
@order_bp.route("/orders/<int:order_id>", methods=["PUT"])
@require_user
def update_order(order_id):
    # Prevent admin from updating orders
    if g.current_user.role == 'admin':
        return jsonify({"message": "Admins cannot update orders"}), 403
    
    order = Order.query.filter_by(id=order_id, user_id=g.current_user.id).first()

    if not order:
        return jsonify({"message": "Order not found"}), 404

    data = request.get_json()
    new_quantity = data.get("quantity")

    if not new_quantity or new_quantity <= 0:
        return jsonify({"message": "Quantity must be greater than 0"}), 400

    product = Product.query.get(order.product_id)

    diff = new_quantity - order.quantity
    if product.stock < diff:
        return jsonify({"message": "Insufficient stock"}), 400

    product.stock -= diff
    order.quantity = new_quantity
    order.total_price = product.price * new_quantity

    db.session.commit()

    return jsonify({"message": "Order updated"}), 200


# ======================
# DELETE ORDER (User only)
# ======================
@order_bp.route("/orders/<int:order_id>", methods=["DELETE"])
@require_user
def delete_order(order_id):
    # Prevent admin from deleting orders
    if g.current_user.role == 'admin':
        return jsonify({"message": "Admins cannot delete orders"}), 403
    
    order = Order.query.filter_by(id=order_id, user_id=g.current_user.id).first()

    if not order:
        return jsonify({"message": "Order not found"}), 404

    product = Product.query.get(order.product_id)
    product.stock += order.quantity

    db.session.delete(order)
    db.session.commit()

    return jsonify({"message": "Order deleted"}), 200


# ======================
# ADMIN: VIEW ALL ORDERS
# ======================
@order_bp.route("/admin/orders", methods=["GET"])
@require_admin
def admin_get_all_orders():
    orders = Order.query.all()
    
    result = []
    for o in orders:
        user = User.query.get(o.user_id)
        product = Product.query.get(o.product_id)
        result.append({
            "id": o.id,
            "user_id": o.user_id,
            "username": user.username if user else "Unknown",
            "product_id": o.product_id,
            "product_name": product.name if product else "Unknown",
            "quantity": o.quantity,
            "total_price": o.total_price
        })
    
    return jsonify(result), 200