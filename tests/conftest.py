"""Shared pytest fixtures."""

import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch) -> TestClient:
    """Provide an app client backed by an isolated temporary database."""
    database_path = tmp_path / "quotes.db"
    monkeypatch.setattr(database, "DATABASE_PATH", database_path)

    with TestClient(app) as test_client:
        yield test_client
