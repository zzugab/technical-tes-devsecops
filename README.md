# DevSecOps CRUD Lab

Adapted from [testdrivenio/fastapi-crud-sync](https://github.com/testdrivenio/fastapi-crud-sync) (MIT; see LICENSE). FastAPI notes CRUD with PostgreSQL, ARM64 Ubuntu base, GitHub Actions, and OpenTelemetry.

## Run on Ubuntu Server ARM64 (or Docker Desktop for development)

Install Docker Engine and Compose v2 using the official Ubuntu installation guide: https://docs.docker.com/engine/install/ubuntu/

```sh
bash scripts/create-secrets.sh
docker compose config --quiet
docker compose up -d --build --wait
python3 scripts/smoke.py
docker compose ps
bash scripts/verify-hardening.sh
```

Swagger: http://localhost:8003/docs (from Mac via SSH tunnel: ssh -L 8003:127.0.0.1:8003 USER@VM_IP).
API listens only on host loopback. Database has no published port. Demo CRUD is not authenticated; do not expose it publicly.

## CI/CD

Open a same-repository PR from development to production. The build-scan-push workflow builds ARM64, tests CRUD with a real database, runs six security checks, and only publishes the exact tested image if gates pass. It uses GitHub's automatic GITHUB_TOKEN with packages: write only in the publishing job. PR images are candidates, not a production release. Review security-reports artifacts in Actions. Do not bypass findings to get a green build.

To deploy a published candidate, set APP_IMAGE to the exact GHCR tag shown in the workflow summary and run docker compose pull app followed by docker compose up -d --no-build --wait. Private packages require authentication with an authorized read:packages token; never commit it.

## Secrets

Run scripts/create-secrets.sh on each deployment host. It generates separate random PostgreSQL admin and app-role passwords without printing values. Docker Compose mounts only required files under /run/secrets. The app reads its password directly; the DB initializes a non-superuser role. Secret files are excluded from Git and build context. Files are read-only (0444) for runtime UIDs, protected by the host parent directory (0700); this is not encrypted storage. For stronger host policy use dedicated UID/GID/ACL or an external secret manager. Rotate database roles and update files together, then recreate services; replacing a file alone does not change an existing PostgreSQL password. Back up the volume first. Do not remove it to rotate production credentials.

## Observability

See observability/README.md. See docs/os-hardening.md for VM hardening guidance. A container image does not replace a fresh Ubuntu VM installation. Runtime verification must be performed on the deployment host.
