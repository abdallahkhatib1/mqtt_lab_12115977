import time
import random
import paho.mqtt.client as mqtt

BROKER = "localhost"
TOPIC = "sensors/humidity"
STUDENT_ID = "12115977"

client = mqtt.Client(client_id=f"pub_humidity_{STUDENT_ID}")
client.connect(BROKER, 1883, 60)

while True:
    hum = random.uniform(30.0, 80.0)
    message = f"{STUDENT_ID} Humidity: {hum:.2f}"
    print(f"[PUBLISH HUMIDITY] {message}")
    client.publish(TOPIC, message)
    time.sleep(3)
