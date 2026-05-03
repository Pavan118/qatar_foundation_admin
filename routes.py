from flask import request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

from app import app
from models import db, Admin, Opportunity


@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.get_json()

    if Admin.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Account already exists'}), 400

    user = Admin(
        full_name=data['full_name'],
        email=data['email'],
        password_hash=generate_password_hash(data['password'])
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({'message': 'Signup successful'})


@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()

    user = Admin.query.filter_by(email=data['email']).first()

    if not user or not check_password_hash(user.password_hash, data['password']):
        return jsonify({'error': 'Invalid email or password'}), 401

    login_user(user)
    return jsonify({'message': 'Login successful'})


@app.route('/api/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logged out'})

@app.route('/api/opportunities', methods=['GET'])
@login_required
def get_opportunities():
    ops = Opportunity.query.filter_by(admin_id=current_user.id).all()

    data = []
    for op in ops:
        data.append({
            "id": op.id,
            "title": op.title,
            "duration": op.duration,
            "start_date": op.start_date,
            "description": op.description,
            "skills": op.skills,
            "category": op.category,
            "future_opportunities": op.future_opportunities,
            "max_applicants": op.max_applicants
        })

    return jsonify(data)
@app.route('/api/opportunities', methods=['POST'])
@login_required
def create_opportunity():
    data = request.get_json()

    op = Opportunity(
        title=data['title'],
        duration=data['duration'],
        start_date=data['start_date'],
        description=data['description'],
        skills=data['skills'],
        category=data['category'],
        future_opportunities=data['future_opportunities'],
        max_applicants=data.get('max_applicants'),
        admin_id=current_user.id
    )

    db.session.add(op)
    db.session.commit()

    return jsonify({"message": "Created"})
@app.route('/api/opportunities/<int:id>', methods=['PUT'])
@login_required
def update_opportunity(id):
    op = Opportunity.query.get_or_404(id)

    data = request.get_json()

    op.title = data['title']
    db.session.commit()

    return jsonify({"message": "Updated"})
@app.route('/api/opportunities/<int:id>', methods=['DELETE'])
@login_required
def delete_opportunity(id):
    op = Opportunity.query.get_or_404(id)

    db.session.delete(op)
    db.session.commit()

    return jsonify({"message": "Deleted"})
