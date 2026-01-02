from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

@app.route("/tradingview/webhook", methods=["POST"])
def webhook():
    data = request.json or {}

    message = f"""📊 TradingView Alert
Symbol: {data.get('symbol')}
Price: {data.get('price')}
Time: {data.get('time')}
"""

    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    response = requests.post(telegram_url, json=payload)
    return jsonify({"status": "ok", "telegram": response.json()})

if __name__ == "__main__":
    app.run()
