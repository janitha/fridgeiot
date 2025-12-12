# Setup

`uv sync` to setup the virtualenv and pull the dependencies.

Populate the `.env` file with the following

```sh
MQTT_HOST=72774a5391cf4a9fb49a4a389e976642.s1.eu.hivemq.cloud
MQTT_PORT=8883
MQTT_TLS=TRUE
MQTT_TLS_INSECURE=FALSE
MQTT_USERNAME=HIVEMQDEVCREDENTIAL123
MQTT_PASSWORD=HIVEMQDEVCREDENTIALPASSWORD123
MQTT_CLIENT_ID=fake-fridge

FRIDGE_ID=fake-fridge
```

# Run

`uv run fakefridge.py` this will randomly generate and several sensors acting as a fake fridge.