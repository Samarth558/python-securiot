
import paho.mqtt.client as mqtt
from cryptography.fernet import Fernet

# Paste the same key printed by publisher
key = input("Enter shared encryption key: ").encode()
cipher = Fernet(key)

broker = "test.mosquitto.org"
topic = "secure/iot/data"

def on_message(client, userdata, msg):
    encrypted = msg.payload
    decrypted = cipher.decrypt(encrypted).decode()
    print(f"Decrypted message received: {decrypted}")

client = mqtt.Client("SecureSubscriber")
client.connect(broker)
client.subscribe(topic)
client.on_message = on_message

print("Waiting for messages...")
client.loop_forever()