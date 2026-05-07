import time
import random
import requests

SERVER_URL = "http://server:5000/data"

while True:
    temp = round(random.uniform(15, 40), 2)
    data = {"temperature": temp}

    try:
        r = requests.post(SERVER_URL, json=data)
        print("Sent:", data, "Status:", r.status_code, flush=True)
    except Exception as e:
        print("Error:", e)

    time.sleep(3)
