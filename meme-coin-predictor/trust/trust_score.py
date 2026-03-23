from collections import Counter

def duplicate_ratio(texts):
    count = Counter(texts)
    duplicates = sum(v for v in count.values() if v > 1)
    return duplicates / len(texts)


def calculate_trust(data):
    texts = [d["text"] for d in data]

    dup = duplicate_ratio(texts)
    engagement = sum(d["likes"] for d in data) / len(data)

    trust = 1

    if dup > 0.3:
        trust -= 0.5

    if engagement < 300:
        trust -= 0.3

    return round(trust, 2), dup, engagement