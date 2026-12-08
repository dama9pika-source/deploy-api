
import requests as r

import webbrowser

import random

api_key = "DEMO_KEY"

api_url = "https://api.nasa.gov/planetary/apod"

date = f"{random.randint(2000, 2022)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"

params = {"api_key": api_key, "hd": "True", "date": date}

try:
    response = r.get(api_url, params=params, timeout=60)
except r.exceptions.RequestException as e:
    print("Не вдалося підключитися до NASA:", e)
    raise SystemExit(1)

print("Статус:", response.status_code)

if response.status_code != 200:
    print(response.text[:300])
else:
    data = response.json()
    print(data["date"])
    print(data["title"])
    print(data["explanation"])
    print(data["url"])
    webbrowser.open(data["url"])
