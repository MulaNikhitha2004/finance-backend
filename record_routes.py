from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Finance, User
from database import db
from sqlalchemy import func

record_bp = Blueprint('record_bp', __name__)

# =========================
# GET RECORDS WITH FILTER
# =========================
@record_bp.route('/records', methods=['GET'])
@jwt_required()
def get_records():
    user_email = get_jwt_identity()
    user = User.query.filter_by(email=user_email).first()

    type_filter = request.args.get('type')
    category_filter = request.args.get('category')
    date_filter = request.args.get('date')

    query = Finance.query.filter_by(user_id=user.id)

    if type_filter:
        query = query.filter_by(type=type_filter)

    if category_filter:
        query = query.filter_by(category=category_filter)

    if date_filter:
        query = query.filter_by(date=date_filter)

    records = query.all()

    output = []
    for r in records:
        output.append({
            "id": r.id,
            "amount": r.amount,
            "type": r.type,
            "category": r.category,
            "date": str(r.date),
            "notes": r.notes
        })

    return jsonify(output)


# =========================
# ADD RECORD
# =========================
@record_bp.route('/add_record', methods=['POST'])
@jwt_required()
def add_record():
    user_email = get_jwt_identity()
    user = User.query.filter_by(email=user_email).first()

    if user.role not in ['admin', 'analyst']:
        return jsonify({"message": "Permission denied"}), 403

    data = request.get_json()

    if not data:
        return jsonify({"message": "No input data"}), 400

    amount = data.get('amount')
    category = data.get('category')
    type_ = data.get('type')
    date = data.get('date')
    notes = data.get('notes')

    if not amount or not category or not type_:
        return jsonify({"message": "Missing required fields"}), 400

    new_record = Finance(
        amount=amount,
        category=category,
        type=type_,
        date=date,
        notes=notes,
        user_id=user.id
    )

    db.session.add(new_record)
    db.session.commit()

    return jsonify({"message": "Record added successfully"}), 201


# =========================
# UPDATE RECORD
# =========================
@record_bp.route('/update_record/<int:id>', methods=['PUT'])
@jwt_required()
def update_record(id):
    user_email = get_jwt_identity()
    user = User.query.filter_by(email=user_email).first()

    if user.role != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    record = Finance.query.filter_by(id=id, user_id=user.id).first()

    if not record:
        return jsonify({"message": "Record not found"}), 404

    data = request.get_json()

    record.amount = data.get('amount', record.amount)
    record.type = data.get('type', record.type)
    record.category = data.get('category', record.category)
    record.date = data.get('date', record.date)
    record.notes = data.get('notes', record.notes)

    db.session.commit()

    return jsonify({"message": "Record updated successfully"})


# =========================
# DELETE RECORD
# =========================
@record_bp.route('/delete_record/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_record(id):
    user_email = get_jwt_identity()
    user = User.query.filter_by(email=user_email).first()

    if user.role != 'admin':
        return jsonify({"message": "Admin access required"}), 403

    record = Finance.query.filter_by(id=id, user_id=user.id).first()

    if not record:
        return jsonify({"message": "Record not found"}), 404

    db.session.delete(record)
    db.session.commit()

    return jsonify({"message": "Record deleted successfully"})


# =========================
# SUMMARY
# =========================
@record_bp.route('/summary', methods=['GET'])
@jwt_required()
def summary():
    user_email = get_jwt_identity()
    user = User.query.filter_by(email=user_email).first()

    if user.role not in ['admin', 'analyst']:
        return jsonify({"message": "Permission denied"}), 403

    income = db.session.query(func.sum(Finance.amount)).filter_by(
        type='income', user_id=user.id
    ).scalar()

    expense = db.session.query(func.sum(Finance.amount)).filter_by(
        type='expense', user_id=user.id
    ).scalar()

    income = income or 0
    expense = expense or 0

    return jsonify({
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    })


# =========================
# CATEGORY SUMMARY
# =========================
@record_bp.route('/category_summary', methods=['GET'])
@jwt_required()
def category_summary():
    user_email = get_jwt_identity()
    user = User.query.filter_by(email=user_email).first()

    results = db.session.query(
        Finance.category,
        func.sum(Finance.amount)
    ).filter_by(user_id=user.id).group_by(Finance.category).all()

    output = []
    for r in results:
        output.append({
            "category": r[0],
            "total": r[1]
        })

    return jsonify(output)