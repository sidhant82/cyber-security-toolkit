from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import hashlib

app = Flask(__name__)
CORS(app)

# -------- Load leaked passwords --------

try:
    with open("leaked_passwords.txt", "r") as file:
        leaked_passwords = [line.strip().lower() for line in file.readlines()]
except:
    leaked_passwords = []

print("Loaded leaked passwords:", leaked_passwords)


# -------- Password Strength Check --------

def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search("[A-Z]", password):
        score += 1

    if re.search("[a-z]", password):
        score += 1

    if re.search("[0-9]", password):
        score += 1

    if re.search("[@#$%^&*()!]", password):
        score += 1

    if score <= 2:
        return "Weak ❌"

    elif score <= 4:
        return "Medium ⚠️"

    else:
        return "Strong ✅"


# -------- Security Suggestions --------

def analyze_security(password):

    issues = []

    if len(password) < 12:
        issues.append("Password should be at least 12 characters")

    if not re.search("[A-Z]", password):
        issues.append("Add uppercase letter")

    if not re.search("[0-9]", password):
        issues.append("Add number")

    if not re.search("[@#$%^&*!]", password):
        issues.append("Add special character")

    if not re.search("[a-z]", password):
        issues.append("Add lowercase letter")

    return issues


# -------- API Route --------

@app.route("/check-password", methods=["POST"])
def check_password():

    data = request.json
    password = data.get("password", "")

    # Password strength
    strength = check_strength(password)

    # Check leaked database
    if password.lower() in leaked_passwords:
        alert = "⚠ This password is leaked. Please choose another password!"
        breached = True
    else:
        alert = "✅ Password not found in leaked database."
        breached = False

    # SHA1 hash
    sha1_hash = hashlib.sha1(password.encode()).hexdigest()

    # Security suggestions
    analysis = analyze_security(password)

    return jsonify({

        "strength": strength,
        "breached": breached,
        "alert": alert,
        "sha1": sha1_hash,
        "analysis": analysis

    })


# -------- Run Server --------

if __name__ == "__main__":
    app.run(debug=True)