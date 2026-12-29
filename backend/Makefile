# ============================================================
# Configuration
# ============================================================

PORT ?= 8000
HOST ?= 127.0.0.1
REDIS_PORT ?= 6379
IS_WINDOWS := $(filter Windows_NT MINGW% MSYS% CYGWIN%,$(OS) $(shell uname -s 2>/dev/null))
COMPOSE_FILE := docker/docker-compose.yaml
DC := $(shell docker compose version >/dev/null 2>&1 && echo docker compose || echo docker-compose)
UV := uv run

# ============================================================
# Django & Setup
# ============================================================

.PHONY: install lock requirements start start-prod test migrate stripe-dev dev seed-events sys-check sys-check-deploy

# Syncs the environment with pyproject.toml / uv.lock
install:
	uv sync

# Updates the uv.lock file based on pyproject.toml
lock:
	uv lock

ifneq ($(strip $(IS_WINDOWS)),)
start:
	docker compose -f docker/docker-compose.yaml up -d --build
else
start:
	$(UV) python manage.py runserver $(HOST):$(PORT)
endif

start-prod:
	$(UV) gunicorn myproject.wsgi:application --bind $(HOST):$(PORT) --workers 3

test:
	$(UV) pytest -v


migrate:
	$(UV) python manage.py makemigrations
	$(UV) python manage.py migrate


stripe-dev:
	stripe listen --events checkout.session.completed --forward-to http://127.0.0.1:8000/events/webhooks/stripe/

dev:
	migrate start

sys-check:
	uv run python manage.py check
sys-check-deploy:
	uv run python manage.py check --deploy

ifeq ($(OS),Windows_NT)
seed-events:
	$(DC) -f "$(COMPOSE_FILE)" run --rm backend python scripts/seed_events.py
createsuperuser:
	$(DC) -f "$(COMPOSE_FILE)" run --rm backend python manage.py createsuperuser

else
seed-events:
	@$(UV) python scripts/seed_events.py
createsuperuser:
	@$(UV) python manage.py createsuperuser
endif


# ============================================================
# Celery
# ============================================================

.PHONY: celery-worker celery-beat

ifeq ($(OS),Windows_NT)
celery-worker:
	$(UV) celery -A backend worker -l info --pool=solo
else
celery-worker:
	$(UV) celery -A backend worker -l info
endif

celery-beat:
	$(UV) celery -A backend beat -l info

# ============================================================
# Redis
# ============================================================

.PHONY: redis-start redis-stop redis-check

redis-start:
	docker start social-event-redis

redis-stop:
	docker stop social-event-redis

redis-check:
	docker exec social-event-redis redis-cli ping

# ============================================================
# Docker
# ============================================================

.PHONY: docker-build docker-run

docker-build:
	docker build -t social-event-app .

docker-run:
	docker run -p $(PORT):8000 social-event-app