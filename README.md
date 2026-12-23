# shortener

URL shortener API (FastAPI + PostgreSQL). Project 3 of my backend learning plan.

## Run it

```bash
cp .env.example .env
docker compose up -d --build
curl localhost:8002/ready
```

API docs: http://localhost:8002/docs

## Develop

```bash
uv sync
uv run pytest -q
uv run ruff check . && uv run ruff format --check .
```

Tests use the `short_test` database in the compose Postgres (port 5435).
