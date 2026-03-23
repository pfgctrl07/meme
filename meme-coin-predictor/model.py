from data.binance import fetch_binance
from data.trends import fetch_trends
from data.coingecko import fetch_coingecko
from utils.coin_map import get_symbol


# 🔥 TRUST SCORE FUNCTION
def calculate_trust(change, volume, trend):
    score = 0

    # 1️⃣ Price + Trend alignment
    if change > 0 and trend > 50:
        score += 0.4
    elif change < 0 and trend > 60:
        score -= 0.3

    # 2️⃣ Volume strength
    if volume > 50000000:
        score += 0.3
    elif volume < 1000000:
        score -= 0.2

    # 3️⃣ Stability
    if abs(change) < 10:
        score += 0.2
    else:
        score -= 0.2

    # Normalize
    score = max(0, min(1, score))
    return round(score, 2)


def predict_coin(coin):
    raw_coin = coin.lower()   # ✅ keep original for APIs

    # 🔥 Binance symbol mapping
    symbol = get_symbol(raw_coin)

    if not symbol:
        return {"error": f"Unsupported coin: {coin}"}

    print("DEBUG → COIN:", raw_coin)
    print("DEBUG → SYMBOL:", symbol)

    # ✅ Fetch REAL data
    price, change, volume = fetch_binance(symbol)
    market_cap, cg_volume = fetch_coingecko(raw_coin)
    trend = fetch_trends(raw_coin)

    print("DEBUG → PRICE:", price)
    print("DEBUG → MARKET CAP:", market_cap)

    # 🚨 API FAILURE CHECK
    if price == 0 or market_cap == 0:
        return {"error": "API failed or coin not found"}

    # 🔥 TRUST SCORE
    trust = calculate_trust(change, volume, trend)

    if trust > 0.7:
        trust_msg = "Strong & Reliable"
    elif trust > 0.4:
        trust_msg = "Moderate"
    else:
        trust_msg = "Weak / Overhyped"

    # ⚡ SPIKE DETECTION
    if volume > 50000000:
        spike = "Volume Spike"
    elif trend > 70:
        spike = "Trend Surge"
    else:
        spike = "Normal"

    # 🔮 PREDICTION SCORE
    sentiment = (change / 100) + (trend / 100)

    score = (
        0.4 * sentiment +
        0.3 * (volume / 100000000) +
        0.3 * (trend / 100)
    )

    if score > 1:
        signal = "Bullish"
    elif score < 0.3:
        signal = "Bearish"
    else:
        signal = "Neutral"

    verdict = "Overhyped" if trust < 0.5 else "Organic"

    # ✅ FINAL RESPONSE
    return {
        "coin": raw_coin.upper(),
        "price": round(price, 2),
        "change": round(change, 2),
        "volume": round(volume),
        "market_cap": round(market_cap),
        "trend_score": trend,
        "spike": spike,
        "trust_score": trust,
        "trust_label": trust_msg,
        "prediction": signal,
        "verdict": verdict
    }