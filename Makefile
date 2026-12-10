SHELL := /bin/bash
.PHONY: help setup dev-ai dev-api dev-web train-sklearn train-torch test up down

help:
	@echo "make setup | dev-ai | dev-api | dev-web | train-sklearn | train-torch | test | up | down"

setup:
	cd apps/web && npm install
	cd services/ai && python -m venv .venv && . .venv/bin/activate && pip install -r requirements-dev.txt
	cd ml && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt -r requirements-torch.txt
	cd apps/api && mvn -q -DskipTests dependency:go-offline

dev-ai:
	cd services/ai && . .venv/bin/activate && uvicorn app.main:app --reload --port 8000

dev-api:
	cd apps/api && mvn spring-boot:run

dev-web:
	cd apps/web && npm run dev

train-sklearn:
	cd ml && . .venv/bin/activate && python src/train_sklearn.py

train-torch:
	cd ml && . .venv/bin/activate && python src/train_pytorch.py

test:
	cd services/ai && . .venv/bin/activate && pytest -q
	cd apps/api && mvn -q test
	cd apps/web && npm run build

up:
	docker compose up --build

down:
	docker compose down
