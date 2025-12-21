import psutil
import time
import requests

url = "http://127.0.0.1:8000/metrics"

while(True):
    cpu = psutil.cpu_percent(interval=1) 
    mem = psutil.virtual_memory().percent
    timestamp = time.time()

    data = {
        "cpu" : cpu,
        "memory" : mem,
        "timestamp" : timestamp
    }

    response = requests.post(url, json = data)

    print(f"Status Code: {response.status_code}")
    print(f"Collected at timestamp: {timestamp}")
    time.sleep(5)