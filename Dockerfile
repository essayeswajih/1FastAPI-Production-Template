FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ./app ./app
COPY alembic.ini .
COPY ./migrations ./migrations
COPY seed_admin.py .

ENV DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/postgres
ENV SECRET_KEY=supersecret

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
