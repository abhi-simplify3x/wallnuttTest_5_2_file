from flask import Flask, request, jsonify, send_from_directory
import re
from datetime import datetime
import json
import os

app = Flask(__name__)
registered_users = []

def validate_name(value, field_name):
    if not value or len(value) < 1 or len(value) > 30:
        return f"{field_name} must be between 1 and 30 characters"
    if not re.match(r'^[A-Za-z]+$', value):
        return f"{field_name} must contain only alphabets"
    return None

def validate_username(value):
    if len(value) < 6 or len(value) > 30:
        return "Username must be between 6 and 30 characters"
    if not re.match(r'^[A-Za-z0-9.]+$', value):
        return "Username can only contain letters, numbers, and periods"
    if any(user['username'] == value for user in registered_users):
        return "Username already taken"
    return None

def validate_password(value):
    if len(value) < 8 or len(value) > 20:
        return "Password must be between 8 and 20 characters"
    if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]+$', value):
        return "Password must contain 1 uppercase, 1 lowercase, 1 digit, and 1 special character"
    return None

def validate_phone(value):
    clean_phone = value.replace('+', '', 1) if value.startswith('+') else value
    if not clean_phone.isdigit():
        return "Phone must be numeric"
    if len(clean_phone) < 10 or len(clean_phone) > 15:
        return "Phone must be 10-15 digits"
    return None

def validate_email(value):
    if value and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', value):
        return "Invalid email format"
    return None

def validate_dob(value):
    if not re.match(r'^\d{2}-\d{2}-\d{4}$', value):
        return "DOB must be DD-MM-YYYY format"
    try:
        day, month, year = map(int, value.split('-'))
        dob = datetime(year, month, day)
        age = (datetime.now() - dob).days // 365
        if age < 13:
            return "Must be at least 13 years old"
    except ValueError:
        return "Invalid date"
    return None

def validate_gender(value):
    if value not in ['Male', 'Female', 'Other', 'Prefer not to say']:
        return "Invalid gender selection"
    return None

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    errors = {}

    errors['firstName'] = validate_name(data.get('firstName', ''), 'First Name')
    errors['lastName'] = validate_name(data.get('lastName', ''), 'Last Name')
    errors['username'] = validate_username(data.get('username', ''))
    errors['password'] = validate_password(data.get('password', ''))

    if data.get('password') != data.get('confirmPassword'):
        errors['confirmPassword'] = "Passwords do not match"

    errors['phone'] = validate_phone(data.get('phone', ''))
    errors['recoveryEmail'] = validate_email(data.get('recoveryEmail', ''))
    errors['dob'] = validate_dob(data.get('dob', ''))
    errors['gender'] = validate_gender(data.get('gender', ''))

    errors = {k: v for k, v in errors.items() if v}

    if errors:
        return jsonify({'success': False, 'errors': errors}), 400

    registered_users.append({
        'username': data['username'],
        'firstName': data['firstName'],
        'lastName': data['lastName'],
        'phone': data['phone'],
        'dob': data['dob'],
        'gender': data['gender']
    })

    return jsonify({'success': True, 'message': 'Registration successful!'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
