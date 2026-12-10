#!/bin/bash

set -e

HYDRA_ROOT="$(cd "$(dirname "$0")" && pwd)"

echo "Starting Hydra infrastructure..."

cd "$HYDRA_ROOT/reference-ecommerce"

docker compose --env-file order-service/.env up -d

echo "Starting Hydra Observer..."

cd "$HYDRA_ROOT/hydra-observer"

source .venv/bin/activate

python manage.py runserver 0.0.0.0:8010
