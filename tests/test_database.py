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


def test_update_and_delete_hit_the_database():
    product = client.post(
        "/products",
        json={"name": "Test Hoodie", "category": "Essential", "price": 100},
    ).json()

    updated = client.patch(f"/products/{product['id']}", json={"price": 150})
    assert updated.json()["price"] == 150
    assert catalog.get_product(product["id"]).price == 150

    assert client.delete(f"/products/{product['id']}").status_code == 204
    assert catalog.get_product(product["id"]) is None
