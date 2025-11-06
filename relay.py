# relay.py
from flask import Flask, request, jsonify
import requests, os

app = Flask(__name__)
DISCORD_WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

@app.route("/", methods=["POST"])
def relay():
    try:
        payload = request.json
        r = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        return jsonify({"status": r.status_code, "response": r.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
