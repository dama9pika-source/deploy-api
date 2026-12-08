import requests as r
import webbrowser
import random
import time

api_key = "15clz3EppCwxet9dg6eXCqUkPktpLk4kb5M1Q0c2"
api_url = "https://api.nasa.gov/planetary/apod"

response = None
for attempt in range(1, 6):
    date = f"{random.randint(2000, 2022)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
    params = {"api_key": api_key, "hd": "True", "date": date}
    try:
        response = r.get(api_url, params=params, timeout=15)
    except r.exceptions.RequestException:
        time.sleep(2)
        continue
    if response.status_code == 200:
        break
    time.sleep(2)

if response is not None and response.status_code == 200:
    data = response.json()
    webbrowser.open(data["url"])
