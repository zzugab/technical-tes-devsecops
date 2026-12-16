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
