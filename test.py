import os
import logging
from flask import Flask, request, jsonify

# Configure logging
logging.basicConfig(
    level=logging.INFO,  # Show all INFO and above messages
    format='%(asctime)s [%(levelname)s] %(message)s',  # Timestamped logs
)

app = Flask(__name__)

@app.route("/")
def home():
    return "Webhook server is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    if not data:
        logging.warning("⚠️ Received request with no JSON")
        return jsonify({"status": "error", "message": "No JSON received"}), 400

    logging.info(f"📩 Received webhook: {data}")

    action = data.get("action", "").lower()
    symbol = data.get("symbol", "UNKNOWN")
    price = data.get("price", "UNKNOWN")

    if action == "buy":
        logging.info(f"🚀 BUY signal for {symbol} at price {price}")
    elif action == "sell":
        logging.info(f"🔻 SELL signal for {symbol} at price {price}")
    else:
        logging.info(f"ℹ️ No action detected, received data: {data}")

    return jsonify({"status": "received"}), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    # debug=False and use_reloader=False to avoid duplicate logs
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)