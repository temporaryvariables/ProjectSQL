# Sneaker API

A teaching project — FastAPI + PostgreSQL running locally via Docker.

## Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

---

## Running Locally

### 1. Start the database

```bash
docker compose up -d
```

This starts a PostgreSQL 15 container on port `5432`. Data is persisted in a Docker volume so it survives restarts.

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the API

```bash
uvicorn main:app --reload
```

The `--reload` flag restarts the server automatically when you save a file — useful during development.

### 4. Open the interactive docs

- Swagger UI: http://localhost:8000/docs
- Raw JSON schema: http://localhost:8000/openapi.json

---

## Stopping Everything

```bash
# Stop the API: Ctrl+C in the terminal running uvicorn

# Stop the database container
docker compose down

# Stop AND delete all data (needed when changing database models)
docker compose down -v
```

---

## Unit Tests

Tests live in `tests/test_sneakers.py` and cover all working endpoints. They use `MagicMock` to replace the database session — no Docker or real DB required.

```bash
pytest tests/ -v
```

| Test | What it checks |
|------|---------------|
| `test_get_sneakers_returns_empty_list` | `GET /sneakers` returns `[]` when DB is empty |
| `test_get_sneakers_returns_all_sneakers` | `GET /sneakers` returns all rows from DB |
| `test_get_sneaker_by_id_returns_sneaker` | `GET /sneakers/{id}` returns the correct sneaker |
| `test_get_sneaker_by_id_returns_404_when_not_found` | `GET /sneakers/{id}` returns 404 for unknown id |
| `test_create_sneaker_returns_201` | `POST /sneakers` returns 201 with the created sneaker |
| `test_create_sneaker_calls_db_correctly` | `POST /sneakers` calls `add`, `commit`, and `refresh` on the DB session |
| `test_create_sneaker_missing_required_field_returns_422` | `POST /sneakers` with incomplete body returns 422 |
| `test_update_sneaker_returns_501_until_implemented` | `PUT /sneakers/{id}` returns 501 (stub for Challenge 1) |
| `test_delete_sneaker_returns_501_until_implemented` | `DELETE /sneakers/{id}` returns 501 (stub for Challenge 1) |

**How the mocking works:**
FastAPI's dependency injection allows swapping `get_db` for a mock in tests:
```python
app.dependency_overrides[get_db] = lambda: mock_db  # inject mock session
# ... run test ...
app.dependency_overrides.clear()                     # restore after test
```

---

## Project Structure

```
├── main.py            # API routes
├── models.py          # Database table definitions (SQLAlchemy)
├── schemas.py         # Request/response shapes (Pydantic)
├── database.py        # DB connection and session setup
├── docker-compose.yml # PostgreSQL container
├── requirements.txt
├── .env               # Database connection string
├── tests/
│   └── test_sneakers.py  # Unit tests (mocked DB)
└── challenges/
    ├── challenge_1.md  # Complete the CRUD
    ├── challenge_2.md  # Add Brand model + relationship
    └── challenge_3.md  # Search & filter query params
```

---

## Challenges

Work through the challenges in order — each one builds on the previous.

| # | Topic | File |
|---|-------|------|
| 1 | Complete PUT and DELETE endpoints | `challenges/challenge_1.md` |
| 2 | Add a Brand model with a foreign key | `challenges/challenge_2.md` |
| 3 | Add search and filter query parameters | `challenges/challenge_3.md` |

---

## Environment Variables

Defined in `.env`:

| Variable | Default value |
|----------|--------------|
| `DATABASE_URL` | `postgresql://sneaker_user:sneaker_pass@localhost:5433/sneaker_db` |

To use a different database, update this value.
