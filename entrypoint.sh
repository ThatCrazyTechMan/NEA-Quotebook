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

# Wait until Postgres accepts TCP connections
sleep 10

# Start the app as an unprivileged user

gosu appuser sh -c "$APP_CMD"