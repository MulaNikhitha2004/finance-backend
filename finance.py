from flask import Blueprint, request, jsonify
from models import Finance
from database import db
from flask_jwt_extended import jwt_required, get_jwt_identity

finance_bp = Blueprint("finance_bp", __name__)

@finance_bp.route("/records", methods=["POST"])
@jwt_required()
def add_record():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"message": "Missing JSON data"}), 400

    amount = data.get("amount")
    category = data.get("category")
    type_ = data.get("type")
    date = data.get("date")
    user_id = get_jwt_identity()

    record = Finance(
        amount=amount,
        category=category,
        type=type_,
        date=date,
        user_id=user_id
    )

    db.session.add(record)
    db.session.commit()

    return jsonify({"message": "Record added successfully"}), 201