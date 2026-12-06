def test_root_redirects_to_homepage(client):
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_list_returns_activity_details(client):
    expected = {
        "description": "A test activity",
        "schedule": "Fridays",
        "max_participants": 3,
        "participants": ["first@example.com", "second@example.com"],
    }

    response = client.get("/activities")

    assert response.status_code == 200
    assert response.json() == {"Test Activity": expected}
