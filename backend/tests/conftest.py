import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.database import SessionLocal, Base, engine
from sqlalchemy_utils import create_database, database_exists, drop_database
import os
import uuid

@pytest.fixture(scope="session", autouse=True)
def setup_db():
    # Uses temp test database (must be configured for CI/CD isolation)
    if not database_exists(engine.url):
        create_database(engine.url)
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="function")
def db_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

@pytest.fixture(scope="function")
def dummy_user(db_session):
    from app.db.models import User
    user_id = f"user-{uuid.uuid4().hex[:8]}"
    user = User(user_id=user_id, name="TestOps", role="OperationsManager", email="testops@org.test")
    db_session.add(user); db_session.commit(); db_session.refresh(user)
    return user
