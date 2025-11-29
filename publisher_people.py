import time
import random
import paho.mqtt.client as mqtt

BROKER = "localhost"
TOPIC = "sensors/people_count"
STUDENT_ID = "12115977"

client = mqtt.Client(client_id=f"pub_people_{STUDENT_ID}")
client.connect(BROKER, 1883, 60)

while True:
    people = random.randint(0, 20)
    message = f"{STUDENT_ID} People count: {people}"
    print(f"[PUBLISH PEOPLE] {message}")
    client.publish(TOPIC, message)
    time.sleep(4)
