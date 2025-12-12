
# Dev Stack

- Telegraf
- InfluxDB3 : 8181
- InfluxDB3-UI : 8087
- Grafana : 3000

## Setup

`podman compose --file compose.yaml up`

Access InfluxDB3-UI at http://localhost:8087 and confirm InfluxDB3 is up and running. 

`podman exec -it influxdb sh -c "influxdb3 create database lasf --token apiv3_ZPLwpqBET0UZCwhH7uwtBrYcc1OK-Hhahv2qXv_sTb0tC0Z3H5stbT-XiFdsuUck489UcjaMRwqtAJte-VL7Lw"`

Access Grafana at http://localhost:3000 with (should login without creds, but if it asks `admin`/`admin`)

- Configure new datasource InfluxDB
- URL: `http://influxdb:8181`
- Custom HTTP Headers `Authorization` with `Bearer apiv3_ZPLwpqBET0UZCwhH7uwtBrYcc1OK-Hhahv2qXv_sTb0tC0Z3H5stbT-XiFdsuUck489UcjaMRwqtAJte-VL7Lw` admin token
- Database: `lasf`

Go to dashboards, and import the sample [dashboard json](./grafana/dashboard-1765577466067.json) file

## Reset

- `podman compose --file compose.yaml down`
- `podman volume rm -a -f` (or mnanually delete the volumes if you have other podman stuff)

# Production Notes

- Generate unique InfluxDB admin token using `podman exec -it influxdb sh -c "influxdb3 create token --admin"` and update the references in telegraf config and grafana. 

# References

- https://docs.docker.com/reference/compose-file/
