# Alembic Migrations

- Use alembic (integrated with SQLAlchemy models) for PostgreSQL migrations.
- Run `alembic revision --autogenerate -m "init"` to create migrations on model change.
- Apply with `alembic upgrade head`.
