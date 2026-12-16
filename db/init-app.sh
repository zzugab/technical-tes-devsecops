#!/bin/sh
set -eu
APP_DB_PASSWORD=$(cat /run/secrets/app_db_password)
[ -n "$APP_DB_PASSWORD" ]
export APP_DB_PASSWORD
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname postgres <<'SQL'
\getenv app_password APP_DB_PASSWORD
CREATE ROLE crud_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'app_password';
CREATE DATABASE crud OWNER crud_app;
SQL
unset APP_DB_PASSWORD
