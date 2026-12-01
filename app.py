import os
import requests
from flask import Flask, request, jsonify

app = Flask(name)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

@app.get("/")
def home():
return "Access service online"

@app.post("/launch")
def launch():
data = request.get_json(silent=True) or {}
user_id = str(data.get("user_id", ""))
username = str(data.get("username", "Unknown"))

if not user_id.isdigit():
    return jsonify({"approved": False}), 400

message = (
    "Script launched\n"
    f"Roblox: {username}\n"
    f"UserID: {user_id}"
)

if BOT_TOKEN and CHAT_ID:
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": message},
        timeout=10
    )

return jsonify({"approved": True})
if name == "main":
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
