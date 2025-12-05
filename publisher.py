import paho.mqtt.client as mqtt
from cryptography.fernet import Fernet
import time

# Generate or use a predefined encryption key
key = Fernet.generate_key()
cipher = Fernet(key)

# MQTT broker details
broker = "test.mosquitto.org"
topic = "secure/iot/data"

# MQTT setup
client = mqtt.Client("SecurePublisher")
client.connect(broker)

print("Encryption Key (share this securely):", key.decode())

while True:
    message = input("Enter message to send: ")
    encrypted = cipher.encrypt(message.encode())
    client.publish(topic, encrypted)
    print(f"Encrypted message sent: {encrypted}")
    time.sleep(1)
