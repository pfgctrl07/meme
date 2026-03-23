import requests

def fetch_binance(symbol="BTCUSDT"):
    try:
        url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"
        data = requests.get(url).json()

        price = float(data["lastPrice"])
        change = float(data["priceChangePercent"])
        volume = float(data["volume"])

        return price, change, volume

    except:
        return 0.0, 0.0, 0.0