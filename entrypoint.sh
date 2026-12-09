#!/bin/bash
set -e

docker-entrypoint.sh postgres \
  -c max_connections=10 \
  -c shared_buffers=32MB \
  -c work_mem=2MB \
  -c maintenance_work_mem=16MB


until pg_isready; do
  sleep 1;
  done

gosu appuser sh -c "$APP_CMD"