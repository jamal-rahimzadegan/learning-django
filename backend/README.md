# Social Event Management

A Django project for managing social events, built with PostgreSQL, Redis, Django REST Framework, and Channels.

## Features

- Create, view, and list social events.
- Associate events with organizers (users) and manage event tickets.
- Interactive API documentation (Swagger UI & Redoc) via `drf-spectacular`.
- Containerized setup with Docker Compose for consistent development across macOS and Windows.

## Project Structure

- `backend/`: Main Django project directory (`settings/`, `urls.py`, `asgi.py`, `wsgi.py`).
- `apps/accounts/`: User authentication and account management.
- `apps/events/`: Event and ticket models, views, API endpoints, and management commands (`seed_events`).
- `docker/`: Docker configuration (`Dockerfile`, `entrypoint.sh`, `docker-compose.yaml`, `docker-compose.override.yml`, `postgres/init.sql`).
- `templates/`: HTML templates.
- `static/`: Static files (CSS, JS, images).

---

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (with Docker Compose v2)
- Git

---

## Quick Start (Docker)

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd learning-django/backend
   ```

2. **Configure environment variables:**
   Create a `.env` file inside `backend/` (if one does not exist) with your required settings:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   POSTGRES_USER=admin
   POSTGRES_PASSWORD=admin
   POSTGRES_DB=django_admin_db
   ```

3. **Build and start the containers:**
   Navigate to `backend/docker` and start PostgreSQL, Redis, and Django:
   ```bash
   cd docker
   docker compose up -d --build
   ```
   > Migrations run automatically via `entrypoint.sh` once the database is healthy.

4. **Create a superuser (required before seeding):**
   ```bash
   docker compose exec django python manage.py createsuperuser
   ```

5. **Seed sample events:**
   ```bash
   docker compose exec django python manage.py seed_events --count 10
   ```

6. **Access the application:**
   - Web App: `http://127.0.0.1:8000/events/`
   - Admin Portal: `http://127.0.0.1:8000/admin/`
   - API Docs (Swagger): `http://127.0.0.1:8000/api/docs/`

---

## Switching Machines & Updating (macOS ↔ Windows)

To avoid database and migration conflicts when working across multiple computers:

### When you change models (on your primary machine)
1. Generate and apply migrations locally:
   ```bash
   docker compose exec django python manage.py makemigrations
   docker compose exec django python manage.py migrate
   ```
2. Commit the new migration files to Git (never commit `.env`, `.venv`, or database volumes):
   ```bash
   git add .
   git commit -m "Update models and migrations"
   git push
   ```

### When pulling updates on another machine
1. Pull the latest code and migration files:
   ```bash
   git pull
   ```
2. Restart or rebuild containers (rebuild if `pyproject.toml` or `Dockerfile` changed):
   ```bash
   cd backend/docker
   docker compose up -d --build
   ```
3. Apply migrations if needed:
   ```bash
   docker compose exec django python manage.py migrate
   ```
   *(Do not run `makemigrations` unless you intentionally modified `models.py` on that machine.)*

---

## Fresh Database Reset (Development Only)

If you ever want to wipe local development data and start from a clean database:

```bash
cd backend/docker
docker compose down -v
docker compose up -d --build
docker compose exec django python manage.py createsuperuser
docker compose exec django python manage.py seed_events --count 10
```