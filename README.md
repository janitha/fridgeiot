# Architecture

## Edge

The IoT devices at the Fridges (eg. RaspberryPI or ESP32, etc), and should be kept simple as possible.

- Read sensor data from hardware probes (eg. temp, opened/closed)
- Publish sensor data to MQQT Broker

## MQQT Broker

For simplicity, using [HiveMQ](https://www.hivemq.com/) which has a free tier. The MQQT broker can be swapped out at a later time if needed.

#### HiveMQ

- For each fridge, create a `PUBLISH_ONLY` credential
- For each backend subscriber, create a `SUBSCRIBE_ONLY`
- For development purposes, create a `PUBLISH_SUBSCRIBE` credentials. 

NOTE: For development purposes, use a seperate HiveMQ account.

## Backend

MQQT --> Telegraf --> InfluxDB --> Grafana

- Telegraf: Subscribes to data from MQQT broker, formats and tags, pushes it to the InfluxDB
- InfluxDB: Storage of sensor data
- Grafana: Nice dashboards to visualize

See the [backend/README.md](./backend/README.md) for more details on deploying this stack. 

# API

For `v1` to keep things simple, the topic will be the fridge/sensor and the value will be a raw float value (not json). 

- `v1/lasf/fridge123/fridge/temp` : `40`
- `v1/lasf/fridge123/fridge/opened` : `0`
- `v1/lasf/fridge123/freezer/temp` : `30`
- `v1/lasf/fridge123/freezer/opened` : `0`
- `v1/lasf/fridge123/battery/voltage` : `12.5`
- `v1/lasf/fridge123/battery/charging` : `1`
- `v1/lasf/fridge123/solar/voltage` : `19`
- `v1/lasf/fridge123/solar/current` : `3.6`

Having this versioned will allow updating the schema (eg. `v2`) to have more complex topic/message format (eg. json). Telegraf in the backend can then be configure to normalize all versions in to the same data format in InfluxDB.

# Development

For development, best you create your OWN free hivemq acocunt and use that (configure the backend and fakefridge to use it)

You can setup the entire backend in your own computer (using podman/docker), see [backend/README.md](./backend/README.md)

To generate fake/test firdge IoT data, use [fakefridge/README.md](./fakefridge/README.md)