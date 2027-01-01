import pytest
from fastapi.testclient import TestClient

from app import catalog, database
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def empty_catalog():
    catalog.clear()
    yield
    catalog.clear()


def test_product_survives_restart():
    created = client.post(
        "/products",
        json={"name": "Saved Hoodie", "category": "Heavyweight", "price": 6500},
    )
    assert created.status_code == 201

    # Simulate an app restart: drop every database connection,
    # then read again from the database file.
    database.engine.dispose()
    database.init_db()

    listed = client.get("/products")
    assert [p["name"] for p in listed.json()] == ["Saved Hoodie"]
    detail = client.get(f"/products/{created.json()['id']}")
    assert detail.json()["price"] == 6500

