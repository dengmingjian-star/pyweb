# User Service

A FastAPI-based user management service with JWT authentication and SQLite.

## Project Structure

```
user-service/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── auth.py          # Authentication endpoints (login, refresh, me)
│   │   │   └── users.py         # User CRUD endpoints
│   │   └── deps.py              # FastAPI dependencies (current user)
│   ├── core/
│   │   ├── config.py            # Application settings
│   │   ├── exceptions.py        # Custom exceptions
│   │   └── security.py          # JWT and password hashing utilities
│   ├── db/
│   │   └── session.py           # Async SQLAlchemy session
│   ├── models/
│   │   └── user.py              # User SQLAlchemy model
│   ├── schemas/
│   │   ├── auth.py              # Auth request/response schemas
│   │   └── user.py              # User request/response schemas
│   ├── services/
│   │   └── user_service.py      # User business logic
│   └── main.py                  # FastAPI application entry point
├── tests/
│   ├── unit/                    # Unit tests
│   └── integration/             # Integration tests
├── alembic/                     # Database migrations
├── .github/workflows/           # CI/CD pipeline
├── Dockerfile                   # Multi-stage Docker build
├── docker-compose.yml           # Docker Compose configuration
├── pyproject.toml               # Poetry dependencies and config
└── README.md
```

## Prerequisites

- Python 3.11+
- Poetry
- Docker & Docker Compose (optional)

## Getting Started

### 1. Install Dependencies

```bash
poetry install
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your secret key
```

### 3. Run Database Migrations

```bash
alembic revision --autogenerate -m "initial migration"
alembic upgrade head
```

### 4. Start the Server

```bash
poetry run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

## Docker

### Development

```bash
docker compose up api
```

### Production

```bash
docker compose -f docker-compose.yml up api --build
```

## Running Tests

```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=app

# Run unit tests only
poetry run pytest tests/unit

# Run integration tests only
poetry run pytest tests/integration
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/login` | Login with email/password |
| POST | `/api/v1/auth/refresh` | Refresh access token |
| GET | `/api/v1/auth/me` | Get current user |

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/users/` | Register new user |
| GET | `/api/v1/users/me` | Get current user profile |
| PATCH | `/api/v1/users/me` | Update current user profile |
| DELETE | `/api/v1/users/me` | Delete current user |
| GET | `/api/v1/users/{id}` | Get user by ID |

## Code Quality

```bash
# Lint with ruff
poetry run ruff check app tests

# Type check with mypy
poetry run mypy app

# Format with ruff
poetry run ruff format app tests
```

## CI/CD

The GitHub Actions workflow (`.github/workflows/ci.yml`) runs on every push and PR:

1. **Lint**: Runs ruff and mypy
2. **Test**: Runs pytest with SQLite
3. **Build**: Builds Docker image on main branch
