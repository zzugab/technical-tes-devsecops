#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose exec -T app id
docker compose exec -T app sh -c 'test -r /run/secrets/app_db_password && test ! -e /run/secrets/postgres_admin_password'
id=$(docker compose ps -q app)
docker inspect --format='User={{.Config.User}} ReadOnly={{.HostConfig.ReadonlyRootfs}} CapDrop={{.HostConfig.CapDrop}} SecurityOpt={{.HostConfig.SecurityOpt}}' "$id"
docker compose ps
