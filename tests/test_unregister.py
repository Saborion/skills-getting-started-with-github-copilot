import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setitem(activities, "Test Activity", {
        "description": "A test activity",
        "schedule": "Fridays",
        "max_participants": 3,
        "participants": ["first@example.com", "second@example.com"],
    })
    return TestClient(app)


def test_unregister_removes_only_the_requested_participant(client):
    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": "first@example.com"},
    )

    assert response.status_code == 200
    assert client.get("/activities").json()["Test Activity"]["participants"] == [
        "second@example.com"
    ]


def test_unregister_reports_missing_participant_or_activity(client):
    missing_participant = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "missing@example.com"}
    )
    missing_activity = client.delete(
        "/activities/Missing/signup", params={"email": "first@example.com"}
    )

    assert missing_participant.status_code == 404
    assert missing_activity.status_code == 404
    assert len(activities["Test Activity"]["participants"]) == 2
