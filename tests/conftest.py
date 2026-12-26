import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_session
from app.main import app
from app.models.base import Base

TEST_DB = "invoice_approval_test"


@pytest.fixture(scope="session")
def engine():
    """Creates the test database once per pytest run, if it is missing."""
    admin = create_engine(settings.database_url, isolation_level="AUTOCOMMIT")
    with admin.connect() as connection:
        query = text("SELECT 1 FROM pg_database WHERE datname = :name")
        if connection.scalar(query, {"name": TEST_DB}) is None:
            connection.execute(text(f"CREATE DATABASE {TEST_DB}"))
    admin.dispose()

    test_engine = create_engine(settings.database_url.set(database=TEST_DB))
    yield test_engine
    test_engine.dispose()


@pytest.fixture
def client(engine):
    """A TestClient whose requests use fresh, empty tables in the test database."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()
