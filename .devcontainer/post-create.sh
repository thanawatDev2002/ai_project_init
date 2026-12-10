#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

echo ">> web"
(cd apps/web && npm install)

echo ">> ai service"
(cd services/ai && python -m venv .venv && . .venv/bin/activate && pip install -q -r requirements-dev.txt)

echo ">> ml (scikit-learn + PyTorch CPU)"
(cd ml && python -m venv .venv && . .venv/bin/activate && pip install -q -r requirements.txt -r requirements-torch.txt)

echo ">> api"
(cd apps/api && mvn -q -B -DskipTests dependency:go-offline)

echo "Done. Run 'make train-sklearn' then 'make dev-ai', 'make dev-api', 'make dev-web'."
