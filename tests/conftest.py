import pytest
from fastapi.testclient import TestClient

from src import app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(app, "activities", {
        "Test Activity": {
            "description": "A test activity",
            "schedule": "Fridays",
            "max_participants": 3,
            "participants": ["first@example.com", "second@example.com"],
        }
    })
    with TestClient(app.app) as client:
        yield client
