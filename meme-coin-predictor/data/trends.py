from pytrends.request import TrendReq

def fetch_trends(keyword="bitcoin"):
    try:
        pytrends = TrendReq()
        pytrends.build_payload([keyword])

        data = pytrends.interest_over_time()

        if not data.empty:
            return int(data[keyword].iloc[-1])

    except:
        pass

    return 50