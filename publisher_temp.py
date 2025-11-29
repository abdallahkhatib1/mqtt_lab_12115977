import time
import random
import paho.mqtt.client as mqtt

BROKER = "localhost"
TOPIC = "sensors/temperature"
STUDENT_ID = "12115977"

client = mqtt.Client(client_id=f"pub_temp_{STUDENT_ID}")
client.connect(BROKER, 1883, 60)

while True:
    temp = random.uniform(20.0, 30.0)
    message = f"{STUDENT_ID} Temperature: {temp:.2f}"
    print(f"[PUBLISH] {message}")
    client.publish(TOPIC, message)
    time.sleep(2)
