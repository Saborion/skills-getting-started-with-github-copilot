def test_unregister_removes_only_the_requested_participant(client):
    email = "first@example.com"

    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": email},
    )

    assert response.status_code == 200
    assert client.get("/activities").json()["Test Activity"]["participants"] == [
        "second@example.com"
    ]


def test_unregister_reports_missing_participant(client):
    original = client.get("/activities").json()

    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "missing@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"
    assert client.get("/activities").json() == original


def test_unregister_reports_missing_activity(client):
    original = client.get("/activities").json()

    response = client.delete(
        "/activities/Missing/signup", params={"email": "first@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
    assert client.get("/activities").json() == original
