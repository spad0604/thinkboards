import paho.mqtt.client as mqtt
import json
import time
import random

THINGSBOARD_HOST = "demo.thingsboard.io"
ACCESS_TOKEN     = "52glG5lqsdhqQUcXezEH" 

client = mqtt.Client()

client.username_pw_set(ACCESS_TOKEN)

try:
    client.connect(THINGSBOARD_HOST, 1883, 60)
    client.loop_start()
    print("Đã kết nối MQTT thành công!")

    while True:
        telemetry = {
            "temperature": random.randint(20, 35),
            "humidity": random.randint(40, 90),
            "mode": "MQTT"
        }
        
        print(f"Gửi MQTT: {telemetry}")
        client.publish("v1/devices/me/telemetry", json.dumps(telemetry))
        
        time.sleep(5)

except KeyboardInterrupt:
    client.loop_stop()
    client.disconnect()