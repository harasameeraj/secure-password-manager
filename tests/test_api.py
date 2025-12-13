from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

# Use YOUR real master password here
MASTER_PWD = "Sameeraj#Secure123"


def test_add_entry():
    response = client.post(
        "/api/v1/entries",
        json={
            "app": "TestApp",
            "username": "tester",
            "password": "test123"
        },
        headers={"X-Master-Password": MASTER_PWD}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_list_entries():
    response = client.get(
        "/api/v1/entries",
        headers={"X-Master-Password": MASTER_PWD}
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_search_entries():
    response = client.get(
        "/api/v1/entries/search?q=TestApp",
        headers={"X-Master-Password": MASTER_PWD}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert any(entry["app"] == "TestApp" for entry in data)
