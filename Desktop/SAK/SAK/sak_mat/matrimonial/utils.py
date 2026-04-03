import requests

def transliterate_to_marathi(text):
    if not text:
        return text

    url = "https://inputtools.google.com/request"
    params = {
        "text": text,
        "itc": "mr-t-i0-und",
        "num": 1,
        "cp": 0,
        "cs": 1,
        "ie": "utf-8",
        "oe": "utf-8",
        "app": "demopage"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        data = response.json()

        if data[0] == "SUCCESS":
            return data[1][0][1][0]
    except Exception:
        pass

    return text
