from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_is_honest_about_practice_store():
    response = client.get("/")
    assert response.status_code == 200
    assert "No real orders" in response.json()["message"]


def test_categories_match_hoodhaus_brief():
    response = client.get("/categories")
    assert response.status_code == 200
    assert response.json()["categories"] == [
        "Essential",
        "Oversized",
        "Heavyweight",
        "Graphic",
        "Zip-Up",
        "Signature",
    ]
