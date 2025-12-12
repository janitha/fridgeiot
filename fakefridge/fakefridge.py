import logging
import os
import random

import paho.mqtt.client as paho

import dotenv
import pprint

log = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

dotenv.load_dotenv()

MQTT_HOST = os.environ["MQTT_HOST"]
MQTT_PORT = int(os.environ["MQTT_PORT"])
MQTT_USERNAME = os.environ["MQTT_USERNAME"]
MQTT_PASSWORD = os.environ["MQTT_PASSWORD"]
MQTT_CLIENT_ID = os.environ["MQTT_CLIENT_ID"]
FRIDGE_ID = os.environ["FRIDGE_ID"]


class FakeFridge:
    def __init__(self, fridge_id: str):
        self.fridge_id = fridge_id

    def get_data(self):
        return {
            "fridge": {
                "temp": f"{random.uniform(35, 40):.1f}",
                "opened": f"{random.choices([1, 0], weights=[0.1, 0.9])[0]}",
            },
            "freezer": {
                "temp": f"{random.uniform(26, 30):.1f}",
                "opened": f"{random.choices([1, 0], weights=[0.1, 0.9])[0]}",
            },
            "battery": {
                "voltage": f"{random.uniform(11, 12.5):.2f}",
                "charging": f"{random.choices([1, 0], weights=[0.7, 0.3])[0]}",
            },
            "solar": {
                "voltage": f"{random.uniform(0, 20):.2f}",
                "current": f"{random.uniform(0, 5):.2f}",
            },
        }

    def get_messages(self):
        data = self.get_data()
        messages = []
        for component, metrics in data.items():
            for metric, value in metrics.items():
                topic = self.topic(component, metric)
                messages.append((topic, value))
        return messages


    def topic(self, component: str, metric: str) -> str:
        return f"lasf/v1/{FRIDGE_ID}/{component}/{metric}"


def on_connect(client, userdata, flags, reason_code, properties):
    if flags.session_present:
        print(f"Connected with session_present {flags}")
    if reason_code == 0:
        print(f"Connected with result code {reason_code}")
    if reason_code > 0:
        print(f"Error connecting {reason_code}")


def on_publish(client, userdata, mid, reason_codes, properties):
    print(f"Published message id {mid}")


def main():

    fridge = FakeFridge(fridge_id="fake-fridge-001")
    messages = fridge.get_messages()
    pprint.pprint(messages)

    client = paho.Client(
        callback_api_version=paho.CallbackAPIVersion.VERSION2,
        client_id=MQTT_CLIENT_ID,
        protocol=paho.MQTTv311,
    )
    client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
    client.tls_set_context()

    client.on_connect = on_connect
    client.on_publish = on_publish

    log.info(f"Connecting to MQTT broker at {MQTT_HOST}:{MQTT_PORT} with client ID {MQTT_CLIENT_ID}")
    client.connect(MQTT_HOST, MQTT_PORT)
    client.loop_start()

    for topic, value in messages:
        log.info(f"Publishing to topic '{topic}': {value}")
        p = client.publish(topic, value)
        p.wait_for_publish()

    client.loop_stop()
    client.disconnect()
    log.info("Disconnected from MQTT broker.")


if __name__ == "__main__":
    main()


