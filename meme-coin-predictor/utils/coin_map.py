def get_symbol(coin):
    mapping = {
        "bitcoin": "BTCUSDT",
        "btc": "BTCUSDT",
        "ethereum": "ETHUSDT",
        "eth": "ETHUSDT",
        "dogecoin": "DOGEUSDT",
        "doge": "DOGEUSDT",
        "shiba": "SHIBUSDT",
        "shiba-inu": "SHIBUSDT",
        "pepe": "PEPEUSDT",
        "solana": "SOLUSDT",
        "sol": "SOLUSDT",
    }

    return mapping.get(coin.lower(), None)