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
until pg_isready -h localhost -U "$POSTGRES_USER" -q; do
  kill -0 "$PG_PID" 2>/dev/null || { echo "Postgres exited"; exit 1; }
  sleep 1
done

# Start the app as an unprivileged user

gosu appuser sh -c "$APP_CMD" &
APP_PID=$!

shutdown() {
  kill -TERM "$APP_PID" 2>/dev/null || true
  kill -INT  "$PG_PID"  2>/dev/null || true
}
trap shutdown SIGTERM SIGINT

# Exit when either process stops, then stop the other
wait -n "$PG_PID" "$APP_PID" || true
shutdown
wait
