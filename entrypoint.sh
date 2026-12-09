#!/bin/bash
set -e

# Start Postgres via the official entrypoint (handles initdb on first run).
# Small footprint settings for a single user.
docker-entrypoint.sh postgres \
  -c max_connections=10 \
  -c shared_buffers=32MB \
  -c work_mem=2MB \
  -c maintenance_work_mem=16MB &
PG_PID=$!


until pg_isready -h localhost -U $POSTGRES_USER -q; do
  sleep 1;
  done


gosu appuser sh -c "$APP_CMD"