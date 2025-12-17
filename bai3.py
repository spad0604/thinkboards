import requests
import json
import time
import random

THINGSBOARD_HOST = "demo.thingsboard.io"
ACCESS_TOKEN     = "52glG5lqsdhqQUcXezEH" 

url = f"http://{THINGSBOARD_HOST}/api/v1/{ACCESS_TOKEN}/telemetry"

try:
    print(f"Bắt đầu gửi HTTP tới: {url}")
    while True:
        telemetry = {
            "temperature": random.randint(25, 30),
            "humidity": random.randint(50, 80),
            "mode": "HTTP"
        }
        
        response = requests.post(url, json=telemetry)
        
        if response.status_code == 200:
            print(f"Gửi HTTP OK: {telemetry}")
        else:
            print(f"Lỗi: {response.status_code}")
            
        time.sleep(5)

except KeyboardInterrupt:
    print("Dừng.")