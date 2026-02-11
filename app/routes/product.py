from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.models.product import Product
from app.extensions import db
from app.schemas.product_schema import ProductSchema
from app.middleware.auth import require_admin

product_bp = Blueprint("product", __name__)
schema = ProductSchema()

# ======================
# CREATE PRODUCT (Admin only)
# ======================
@product_bp.route("/products", methods=["POST"])
@require_admin
def create_product():
    data = schema.load(request.json)

    product = Product(
        name=data["name"],
        price=data["price"],
        stock=data["stock"]
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"message": "Product created"}), 201


# ======================
# GET ALL PRODUCTS (Public - no authentication required)
# ======================
@product_bp.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    return jsonify([
        {
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "stock": p.stock
        }
        for p in products
    ]), 200


# ======================
# UPDATE PRODUCT (Admin only)
# ======================
@product_bp.route("/products/<int:product_id>", methods=["PUT"])
@require_admin
def update_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    data = request.get_json()

    if "stock" in data and data["stock"] < 0:
        return jsonify({"message": "Stock cannot be less than 0"}), 400

    if "price" in data and data["price"] < 0:
        return jsonify({"message": "Price cannot be less than 0"}), 400

    product.name = data.get("name", product.name)
    product.price = data.get("price", product.price)
    product.stock = data.get("stock", product.stock)

    db.session.commit()

    return jsonify({"message": "Product updated"}), 200


# ======================
# DELETE PRODUCT (Admin only)
# ======================
@product_bp.route("/products/<int:product_id>", methods=["DELETE"])
@require_admin
def delete_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "Product deleted"}), 200
