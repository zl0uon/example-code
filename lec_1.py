# chall.py
from flask import Flask, request

app = Flask(__name__)

FLAG = "FLAG{burp_is_powerful}"

@app.route("/login")
def login():
    user = request.args.get("user", "")
    role = request.args.get("role", "guest")

    if user == "admin" and role == "admin":
        return FLAG
    return "Access Denied"

app.run(host="0.0.0.0", port=5000)
