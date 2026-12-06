def test_signup_adds_participant_once(client):
    email = "new@example.com"
    original = client.get("/activities").json()["Test Activity"]["participants"]

    response = client.post("/activities/Test%20Activity/signup", params={"email": email})

    assert response.status_code == 200
    assert client.get("/activities").json()["Test Activity"]["participants"] == [*original, email]


def test_duplicate_signup_preserves_registrations(client):
    original = client.get("/activities").json()
    email = original["Test Activity"]["participants"][0]

    response = client.post("/activities/Test%20Activity/signup", params={"email": email})

    assert response.status_code == 400
    assert client.get("/activities").json() == original


def test_signup_for_missing_activity_preserves_registrations(client):
    original = client.get("/activities").json()

    response = client.post("/activities/Missing/signup", params={"email": "new@example.com"})

    assert response.status_code == 404
    assert client.get("/activities").json() == original
