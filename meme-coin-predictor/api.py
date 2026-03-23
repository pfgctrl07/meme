from flask import Flask, jsonify
from flask_cors import CORS
from model import predict_coin
from data.coingecko import get_trending_coins

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({"message": "Crypto Trend API Running 🚀"})


@app.route("/predict/<coin>")
def predict(coin):
    data = predict_coin(coin)

    if "error" in data:
        return jsonify({"status": "error", "message": data["error"]})

    return jsonify({
        "status": "success",
        "data": data
    })


@app.route("/alert/<coin>")
def alert(coin):
    data = predict_coin(coin)

    if "error" in data:
        return jsonify({"status": "error", "message": data["error"]})

    if data["change"] > 5 and data["trend_score"] > 70:
        alert_msg = "🚨 STRONG BUY SIGNAL"
    elif data["change"] < -5:
        alert_msg = "⚠️ SELL ALERT"
    else:
        alert_msg = "No strong signal"

    return jsonify({
        "coin": coin,
        "alert": alert_msg,
        "data": data
    })


@app.route("/trending")
def trending():
    coins = get_trending_coins()
    return jsonify({"trending": coins})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)