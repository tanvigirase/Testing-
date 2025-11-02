from flask import Blueprint, request, jsonify
from ..models import Product
from .. import db

products_bp = Blueprint("products", __name__)

@products_bp.route("/", methods=["GET"])
def list_all():
    q = Product.list_all(db.session)
    return jsonify([p.to_dict() for p in q]), 200

@products_bp.route("/<int:product_id>", methods=["GET"])
def read(product_id):
    p = Product.read(db.session, product_id)
    if not p:
        return jsonify({"error": "Not found"}), 404
    return jsonify(p.to_dict()), 200

@products_bp.route("/", methods=["POST"])
def create():
    data = request.get_json() or {}
    required = ["name", "category", "price"]
    if not all(k in data for k in required):
        return jsonify({"error": "missing fields"}), 400
    p = Product.create(db.session, **data)
    return jsonify(p.to_dict()), 201

@products_bp.route("/<int:product_id>", methods=["PUT", "PATCH"])
def update(product_id):
    data = request.get_json() or {}
    p = Product.update(db.session, product_id, **data)
    if not p:
        return jsonify({"error": "Not found"}), 404
    return jsonify(p.to_dict()), 200

@products_bp.route("/<int:product_id>", methods=["DELETE"])
def delete(product_id):
    success = Product.delete(db.session, product_id)
    if not success:
        return jsonify({"error": "Not found"}), 404
    return jsonify({"deleted": True}), 200

@products_bp.route("/search", methods=["GET"])
def search():
    name = request.args.get("name")
    category = request.args.get("category")
    availability = request.args.get("in_stock")
    if name:
        results = Product.find_by_name(db.session, name)
    elif category:
        results = Product.find_by_category(db.session, category)
    elif availability is not None:
        val = availability.lower() in ("1", "true", "yes")
        results = Product.find_by_availability(db.session, val)
    else:
        results = Product.list_all(db.session)
    return jsonify([p.to_dict() for p in results]), 200
