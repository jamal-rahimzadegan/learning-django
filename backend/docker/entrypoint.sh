#!/usr/bin/env sh
set -e

DB_HOST="${POSTGRES_HOST:-db}"
DB_PORT="${POSTGRES_PORT:-5432}"
MARKER_DIR="/app/.docker_state"
MIGRATIONS_HASH="$(find . -path '*/migrations/*.py' -type f | sort | xargs sha256sum 2>/dev/null | sha256sum | awk '{print $1}')"
MARKER_FILE="$MARKER_DIR/migrations.sha256"

until nc -z "$DB_HOST" "$DB_PORT"; do
  sleep 1
done

mkdir -p "$MARKER_DIR"

if [ ! -f "$MARKER_FILE" ] || [ "$(cat "$MARKER_FILE")" != "$MIGRATIONS_HASH" ]; then
  python manage.py migrate --noinput
  echo "$MIGRATIONS_HASH" > "$MARKER_FILE"
fi

exec "$@"