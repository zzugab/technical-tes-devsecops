#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
umask 077
mkdir -p secrets
chmod 700 secrets
for name in app_db_password postgres_admin_password; do
  if [ ! -s "secrets/$name" ]; then
    openssl rand -hex 32 > "secrets/$name"
  fi
  chmod 444 "secrets/$name"
done
echo 'Secret files ready; values not printed.'
