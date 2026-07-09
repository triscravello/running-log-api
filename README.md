# Running Log API

A REST API for logging runs and analyzing training data, built with FastAPI and clean architecture.

## Architecture

```
HTTP Request
    └── Routes (app/api/)         # HTTP handling only
            └── Services (app/services/)  # Business logic
                    └── Repositories (app/repositories/)  # DB access
                            └── SQLAlchemy Models (app/models/)
```

## Tech Stack

- Python 3.12
- FastAPI 0.139.0
- SQLAlchemy 2.0.51
- Pydantic-settings 2.14.2
- pytest 9.1.1
- httpx 0.28.1
- Docker

## Setup

### Local

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
fastapi dev app/main.py
```

### Docker

```bash
docker compose up --build
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | /runs | Log a new run |
| GET | /runs | List all runs |
| GET | /runs/{id} | Get a single run |
| GET | /runs/weekly-summary | Get current week stats |
| DELETE | /runs/{id} | Delete a run |

## Testing

```bash
pytest -v
# or inside Docker:
docker compose run app pytest -v
```

## Key Concepts Learned

- Clean 3-layer architecture (routes, services, repositories)
- Dependency injection with FastAPI Depends
- Pydantic v2 validation and ORM mode
- pytest fixtures and dependency overrides for testing
- Docker containerization

## What I'd Add Next

- PostgreSQL support
- Authentication
- Pagination for run list
- Personal records tracking