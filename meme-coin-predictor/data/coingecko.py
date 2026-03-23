import requests

def fetch_coingecko(coin="bitcoin"):
    try:
        url = f"https://api.coingecko.com/api/v3/coins/{coin}"

        headers = {
            "accept": "application/json",
            "user-agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print("CoinGecko Error:", response.status_code)
            return 0, 0

        data = response.json()

        market_cap = data["market_data"]["market_cap"]["usd"]
        volume = data["market_data"]["total_volume"]["usd"]

        return market_cap, volume

    except Exception as e:
        print("CoinGecko Exception:", e)
        return 0, 0


def get_trending_coins():
    try:
        url = "https://api.coingecko.com/api/v3/search/trending"

        headers = {
            "accept": "application/json",
            "user-agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            return []

        data = response.json()

        coins = [c["item"]["id"] for c in data["coins"]]
        return coins

    except:
        return []