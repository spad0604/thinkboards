import paho.mqtt.client as mqtt
import json
import time
import random

THINGSBOARD_HOST = "demo.thingsboard.io" 
ACCESS_TOKEN = "ZCzzKhWDsHOhKFlAAJct"   

client = mqtt.Client()

client.username_pw_set(ACCESS_TOKEN)

try:
    print(f"Đang kết nối tới {THINGSBOARD_HOST}...")
    client.connect(THINGSBOARD_HOST, 1883, 60)
    client.loop_start()
    print("Kết nối thành công!")

    while True:
        telemetry_data = {
            "temperature": random.randint(20, 35),
            "humidity": random.randint(40, 90),
            "status": "Active"
        }
        
        print(f"Đang gửi dữ liệu: {telemetry_data}")
        client.publish("v1/devices/me/telemetry", json.dumps(telemetry_data))
        
        time.sleep(5) 

except KeyboardInterrupt:
    print("Dừng chương trình.")
    client.loop_stop()
    client.disconnect()
except Exception as e:
    print(f"Có lỗi xảy ra: {e}")