import requests

url = "https://api.nasdaq.com/api/ipo/calendar"
headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Referer": "https://www.nasdaq.com/"
}

r = requests.get(url, headers=headers)
data = r.json()

print(data["data"]["upcoming"].keys())
