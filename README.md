# Gmail Registration Form

A complete Gmail user registration form implementation with comprehensive validation.

## Features

- **Client-side validation** with real-time feedback
- **Python Flask backend** for server-side validation
- All validation rules as per user story requirements
- Beautiful responsive UI
- Success notification on registration

## Validation Rules

### First Name & Last Name
- Length: 1-30 characters
- Alphabets only (A-Z, a-z)

### Username (Email ID)
- Length: 6-30 characters
- Letters, numbers, periods only
- Must be unique

### Password
- Length: 8-20 characters
- 1 uppercase, 1 lowercase, 1 digit, 1 special character

### Confirm Password
- Must match Password field

### Phone Number
- Length: 10-15 digits
- Numeric only (optional + prefix)

### Recovery Email
- Optional field
- Valid email format when provided

### Date of Birth
- Format: DD-MM-YYYY
- User must be ≥13 years old

### Gender
- Dropdown: Male, Female, Other, Prefer not to say

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Flask application:
```bash
python app.py
```

3. Open browser and navigate to:
```
http://localhost:5000
```

## Files

- `index.html` - Frontend registration form with validation
- `app.py` - Python Flask backend (under 100 lines)
- `requirements.txt` - Python dependencies

## Usage

1. Fill in all required fields marked with *
2. Real-time validation will show errors as you fill the form
3. Submit button is enabled only when all validations pass
4. Success message displayed upon successful registration

## Tech Stack

- HTML5, CSS3, JavaScript (Vanilla)
- Python 3.x
- Flask web framework
