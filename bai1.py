import paho.mqtt.client as mqtt
import json
import time

THINGSBOARD_HOST = "demo.thingsboard.io"
PROVISION_KEY    = "uhwxoa5g3080jd4c14ja"     
PROVISION_SECRET = "x5pyr7014k5mipa3mcja"
DEVICE_NAME      = "Giap_Nguyen_Device"  

def on_message(client, userdata, msg):
    print("-> Đã nhận phản hồi từ Server!")
    data = json.loads(msg.payload.decode("utf-8"))
    
    if data.get("status") == "SUCCESS":
        print("====== ĐĂNG KÝ THÀNH CÔNG ======")
        print("Device mới đã được tạo trên ThingsBoard.")
        print("ACCESS TOKEN CỦA BẠN LÀ:")
        print(data.get("credentialsValue")) 
        print("==================================")
        print("(Hãy copy Access Token này để dùng cho Bài 2 và 3)")
        client.disconnect()
    else:
        print("Đăng ký thất bại:", data)

client = mqtt.Client()
client.on_message = on_message

client.username_pw_set(username="provision")
client.connect(THINGSBOARD_HOST, 1883, 60)

client.subscribe("/provision/response")
client.loop_start()

request_data = {
    "deviceName": DEVICE_NAME,
    "provisionDeviceKey": PROVISION_KEY,
    "provisionDeviceSecret": PROVISION_SECRET
}
print(f"Đang gửi yêu cầu đăng ký cho thiết bị '{DEVICE_NAME}'...")
client.publish("/provision/request", json.dumps(request_data))

time.sleep(5)
client.loop_stop()