# SigNoz and OpenTelemetry

Install self-hosted SigNoz using Docker Compose in the Ubuntu VM using the official guide: https://signoz.io/docs/install/docker/. The stack includes ClickHouse and needs substantial memory; stop unused containers and use a VM with sufficient RAM.

Once collector HTTP port 4318 is reachable from the app container, run:
```sh
OTEL_EXPORTER=otlp OTEL_ENDPOINT=http://host.docker.internal:4318 docker compose up -d --no-build --force-recreate app
python3 scripts/smoke.py
docker compose logs --tail=100 app
```
On Linux, the Compose extra_hosts mapping resolves host.docker.internal to the host gateway. If collector is bound only to loopback, use a shared Docker network and collector service DNS instead, or configure a reachable private listener. Do not open the ingestion port to the public Internet. If the app image is not built yet, omit --no-build.

Use SSH port forwarding for dashboard access from your Mac (ssh -L 8080:127.0.0.1:8080 USER@VM_IP). Open http://localhost:8080, then find service crud-api under Services and inspect traces, request metrics and logs. Verify real telemetry before reporting success. Exporters are disabled by default for isolated CI tests.

## Loki and Grafana gateway
Install SigNoz separately first. Its OTLP HTTP endpoint must be reachable privately from the gateway. From repository root:
```sh
docker network inspect devsecops-telemetry >/dev/null 2>&1 || docker network create devsecops-telemetry
read -rs -p 'Grafana admin password: ' GRAFANA_ADMIN_PASSWORD; echo
export GRAFANA_ADMIN_PASSWORD
export SIGNOZ_OTLP_ENDPOINT=http://host.docker.internal:4318
docker compose -p devsecops-observability -f observability/docker-compose.yml up -d
# Export APP_IMAGE with the exact published candidate tag first.
docker compose -f docker-compose.yml -f observability/app-override.yaml up -d --no-build --wait
python3 scripts/smoke.py
docker compose -p devsecops-observability -f observability/docker-compose.yml logs --tail=100 collector loki
```
Use the same Docker user/context throughout. Forward Grafana port 3000 and SigNoz port 8080 via SSH. In Grafana Explore select Loki and query `{service_name="crud-api"}`. Check SigNoz Services and Logs for crud-api. Never expose unauthenticated ingestion publicly. If SigNoz binds only to loopback, attach its collector to the shared network and use its service DNS as SIGNOZ_OTLP_ENDPOINT.
This collects application OTLP logs, not arbitrary Docker stdout/stderr. Loki uses single-node filesystem storage and seven-day retention for lab use. Verify image tags, ARM64 support and runtime connectivity before deployment. Base Compose and CI are unchanged.
