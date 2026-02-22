# ReadyToUseFastApi

Production-ready FastAPI template with async SQLAlchemy, Alembic migrations, JWT auth, and Docker Compose for fast deployment.

Quick links
- Files:
  - [Dockerfile](Dockerfile)
  - [docker-compose.yml](docker-compose.yml)
  - [alembic.ini](alembic.ini)
  - [alembic_migration.sh](alembic_migration.sh)
  - [seed_admin.py](seed_admin.py)
  - [requirements.txt](requirements.txt)
  - [migrations/](migrations/)
  - [app/main.py](app/main.py)
  - [app/api/auth.py](app/api/auth.py)
  - [app/api/deps.py](app/api/deps.py)
  - [app/api/users.py](app/api/users.py)
  - [app/core/config.py](app/core/config.py)
  - [app/core/security.py](app/core/security.py)
  - [app/db/session.py](app/db/session.py)
  - [app/db/base.py](app/db/base.py)
  - [app/models/user.py](app/models/user.py)
  - [app/repositories/user_repo.py](app/repositories/user_repo.py)
  - [app/services/user_service.py](app/services/user_service.py)
  - [app/schemas/user.py](app/schemas/user.py)

- Important symbols:
  - [`app.core.security.create_access_token`](app/core/security.py)
  - [`app.core.security.create_refresh_token`](app/core/security.py)
  - [`app.core.security.hash_password`](app/core/security.py)
  - [`app.core.security.verify_password`](app/core/security.py)
  - [`app.db.session.AsyncSessionLocal`](app/db/session.py)
  - [`app.db.session.get_db`](app/db/session.py)
  - [`app.models.user.User`](app/models/user.py)
  - [`app.repositories.user_repo.UserRepository`](app/repositories/user_repo.py)
  - [`app.services.user_service.UserService`](app/services/user_service.py)
  - [`app.services.user_service.UserService.register_user`](app/services/user_service.py)
  - [`app.services.user_service.UserService.authenticate_user`](app/services/user_service.py)
  - [`app.api.deps.get_current_user`](app/api/deps.py)
  - [`app.api.deps.admin_required`](app/api/deps.py)
  - [`app.api.auth.login`](app/api/auth.py)
  - [`app.api.auth.register`](app/api/auth.py)
  - [`app.api.auth.refresh_token`](app/api/auth.py)
  - [`app.api.users.profile`](app/api/users.py)
  - [`app.api.users.admin_only`](app/api/users.py)
  - [`app.schemas.user.UserCreate`](app/schemas/user.py)
  - [`app.schemas.user.UserResponse`](app/schemas/user.py)

Prerequisites
- Docker & Docker Compose (recommended)
- Or Python 3.11+, virtualenv, PostgreSQL (or default sqlite for quick tests)

Quick start (Docker Compose)
1. Build and run:
   ```sh
   docker-compose up --build
   ```
   This runs migrations, seeds the admin via [seed_admin.py](seed_admin.py), and starts Uvicorn serving [app/main.py](app/main.py) on port 8000.

2. API docs: http://localhost:8000/docs

Run locally without Docker
1. Create venv and install:
   ```sh
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Configure env vars (example):
   ```sh
   export DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/postgres
   export SECRET_KEY=supersecret
   ```

3. Run migrations:
   ```sh
   alembic upgrade head
   ```

4. Seed admin:
   ```sh
   python seed_admin.py
   ```

5. Start dev server:
   ```sh
   uvicorn app.main:app --reload
   ```

Auth summary
- Register / login / refresh endpoints: see [app/api/auth.py](app/api/auth.py)
  - [`app.api.auth.register`](app/api/auth.py) -> registers user and returns tokens
  - [`app.api.auth.login`](app/api/auth.py) -> returns access & refresh tokens
  - [`app.api.auth.refresh_token`](app/api/auth.py) -> exchanges refresh for new access token
- Protected endpoints use:
  - [`app.api.deps.get_current_user`](app/api/deps.py)
  - [`app.api.deps.admin_required`](app/api/deps.py)
- User endpoints: [app/api/users.py](app/api/users.py) (`profile`, `admin-only`)

Database & models
- Async DB session: [`app.db.session.AsyncSessionLocal`](app/db/session.py) and [`app.db.session.get_db`](app/db/session.py)
- User model: [`app.models.user.User`](app/models/user.py)
- Repository: [`app.repositories.user_repo.UserRepository`](app/repositories/user_repo.py)
- Service: [`app.services.user_service.UserService`](app/services/user_service.py) (uses [`app.core.security.hash_password`](app/core/security.py))

Notes
- JWT config and token expiry in [app/core/config.py](app/core/config.py) and [app/core/security.py](app/core/security.py) (`ACCESS_TOKEN_EXPIRE_MINUTES`, `REFRESH_TOKEN_EXPIRE_MINUTES`).
- Alembic configuration in [alembic.ini](alembic.ini). Use [alembic_migration.sh](alembic_migration.sh) for convenience.

If you want, I can add:
- CI (GitHub Actions) workflow to build image and run tests
- .env.example
- Minimal CONTRIBUTING.md

```// filepath: /home/wajih/Desktop/ReadyToUseFastApi/README.md
# ReadyToUseFastApi

Production-ready FastAPI template with async SQLAlchemy, Alembic migrations, JWT auth, and Docker Compose for fast deployment.

Quick links
- Files:
  - [Dockerfile](Dockerfile)
  - [docker-compose.yml](docker-compose.yml)
  - [alembic.ini](alembic.ini)
  - [alembic_migration.sh](alembic_migration.sh)
  - [seed_admin.py](seed_admin.py)
  - [requirements.txt](requirements.txt)
  - [migrations/](migrations/)
  - [app/main.py](app/main.py)
  - [app/api/auth.py](app/api/auth.py)
  - [app/api/deps.py](app/api/deps.py)
  - [app/api/users.py](app/api/users.py)
  - [app/core/config.py](app/core/config.py)
  - [app/core/security.py](app/core/security.py)
  - [app/db/session.py](app/db/session.py)
  - [app/db/base.py](app/db/base.py)
  - [app/models/user.py](app/models/user.py)
  - [app/repositories/user_repo.py](app/repositories/user_repo.py)
  - [app/services/user_service.py](app/services/user_service.py)
  - [app/schemas/user.py](app/schemas/user.py)

- Important symbols:
  - [`app.core.security.create_access_token`](app/core/security.py)
  - [`app.core.security.create_refresh_token`](app/core/security.py)
  - [`app.core.security.hash_password`](app/core/security.py)
  - [`app.core.security.verify_password`](app/core/security.py)
  - [`app.db.session.AsyncSessionLocal`](app/db/session.py)
  - [`app.db.session.get_db`](app/db/session.py)
  - [`app.models.user.User`](app/models/user.py)
  - [`app.repositories.user_repo.UserRepository`](app/repositories/user_repo.py)
  - [`app.services.user_service.UserService`](app/services/user_service.py)
  - [`app.services.user_service.UserService.register_user`](app/services/user_service.py)
  - [`app.services.user_service.UserService.authenticate_user`](app/services/user_service.py)
  - [`app.api.deps.get_current_user`](app/api/deps.py)
  - [`app.api.deps.admin_required`](app/api/deps.py)
  - [`app.api.auth.login`](app/api/auth.py)
  - [`app.api.auth.register`](app/api/auth.py)
  - [`app.api.auth.refresh_token`](app/api/auth.py)
  - [`app.api.users.profile`](app/api/users.py)
  - [`app.api.users.admin_only`](app/api/users.py)
  - [`app.schemas.user.UserCreate`](app/schemas/user.py)
  - [`app.schemas.user.UserResponse`](app/schemas/user.py)

Prerequisites
- Docker & Docker Compose (recommended)
- Or Python 3.11+, virtualenv, PostgreSQL (or default sqlite for quick tests)

Quick start (Docker Compose)
1. Build and run:
   ```sh
   docker-compose up --build
   ```
   This runs migrations, seeds the admin via [seed_admin.py](seed_admin.py), and starts Uvicorn serving [app/main.py](app/main.py) on port 8000.

2. API docs: http://localhost:8000/docs

Run locally without Docker
1. Create venv and install:
   ```sh
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Configure env vars (example):
   ```sh
   export DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/postgres
   export SECRET_KEY=supersecret
   ```

3. Run migrations:
   ```sh
   alembic upgrade head
   ```

4. Seed admin:
   ```sh
   python seed_admin.py
   ```

5. Start dev server:
   ```sh
   uvicorn app.main:app --reload
   ```

Auth summary
- Register / login / refresh endpoints: see [app/api/auth.py](app/api/auth.py)
  - [`app.api.auth.register`](app/api/auth.py) -> registers user and returns tokens
  - [`app.api.auth.login`](app/api/auth.py) -> returns access & refresh tokens
  - [`app.api.auth.refresh_token`](app/api/auth.py) -> exchanges refresh for new access token
- Protected endpoints use:
  - [`app.api.deps.get_current_user`](app/api/deps.py)
  - [`app.api.deps.admin_required`](app/api/deps.py)
- User endpoints: [app/api/users.py](app/api/users.py) (`profile`, `admin-only`)

Database & models
- Async DB session: [`app.db.session.AsyncSessionLocal`](app/db/session.py) and [`app.db.session.get_db`](app/db/session.py)
- User model: [`app.models.user.User`](app/models/user.py)
- Repository: [`app.repositories.user_repo.UserRepository`](app/repositories/user_repo.py)
- Service: [`app.services.user_service.UserService`](app/services/user_service.py) (uses [`app.core.security.hash_password`](app/core/security.py))

Notes
- JWT config and token expiry in [app/core/config.py](app/core/config.py) and [app/core/security.py](app/core/security.py) (`ACCESS_TOKEN_EXPIRE_MINUTES`, `REFRESH_TOKEN_EXPIRE_MINUTES`).
- Alembic configuration in [alembic.ini](alembic.ini). Use [alembic_migration.sh](alembic_migration.sh) for convenience.
