from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Dummy credentials for demo
DUMMY_USER = {"email": "user@example.com", "password": "password123"}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"success": False, "message": "Email and password required"}), 400

    if email == DUMMY_USER["email"] and password == DUMMY_USER["password"]:
        return jsonify({"success": True, "message": "Login successful"})
    else:
        return jsonify({"success": False, "message": "Invalid credentials"}), 401


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "0") == "1"
    port = int(os.getenv("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
