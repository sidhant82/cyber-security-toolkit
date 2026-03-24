from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import hashlib
import os

app = Flask(__name__)
CORS(app)

LEAK_FILE = "leaked_passwords.txt"

# -------- Load leaked passwords --------

def load_leaks():
    if not os.path.exists(LEAK_FILE):
        return []

    with open(LEAK_FILE, "r") as file:
        return [line.strip().lower() for line in file.readlines()]

leaked_passwords = load_leaks()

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


# -------- Check Password API --------

@app.route("/check-password", methods=["POST"])
def check_password():

    data = request.json
    password = data.get("password", "")

    strength = check_strength(password)

    if password.lower() in leaked_passwords:
        alert = "⚠ This password is leaked!"
        breached = True
    else:
        alert = "✅ Safe password"
        breached = False

    sha1_hash = hashlib.sha1(password.encode()).hexdigest()

    analysis = analyze_security(password)

    return jsonify({
        "strength": strength,
        "breached": breached,
        "alert": alert,
        "sha1": sha1_hash,
        "analysis": analysis
    })


# -------- 🔥 NEW: Add Leak Password API --------

@app.route("/add-leak", methods=["POST"])
def add_leak():

    global leaked_passwords

    data = request.json
    password = data.get("password", "").strip().lower()

    if not password:
        return jsonify({"error": "Password empty"}), 400

    if password in leaked_passwords:
        return jsonify({"message": "Password already exists"}), 200

    try:
        with open(LEAK_FILE, "a") as f:
            f.write(password + "\n")

        leaked_passwords.append(password)

        return jsonify({
            "message": "🔥 Password added to leak database"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -------- Optional: Get All Leaks --------

@app.route("/get-leaks", methods=["GET"])
def get_leaks():
    return jsonify({"leaks": leaked_passwords})


# -------- Run Server --------

if __name__ == "__main__":
    app.run(debug=True)