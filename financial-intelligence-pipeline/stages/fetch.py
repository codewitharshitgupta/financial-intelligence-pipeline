import requests

def fetch_content(sources):
    data = []

    for url in sources:
        try:
            res = requests.get(url, timeout=10)
            data.append({"url": url, "html": res.text})
        except:
            print("Failed:", url)

    return data