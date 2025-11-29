import paho.mqtt.client as mqtt

BROKER = "localhost"
TOPIC = "sensors/people_count"
STUDENT_ID = "12115977"

def on_connect(client, userdata, flags, rc):
    print(f"[{STUDENT_ID}] Connected to MQTT Broker with code {rc}")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print(f"[PEOPLE RECEIVED] Topic: {msg.topic} | Message: {msg.payload.decode()}")

client = mqtt.Client(client_id=f"sub_people_{STUDENT_ID}")
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)
client.loop_forever()
