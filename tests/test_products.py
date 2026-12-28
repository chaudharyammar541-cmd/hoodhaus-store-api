import pytest
from fastapi.testclient import TestClient

from app import catalog
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def empty_catalog():
    catalog.clear()
    yield
    catalog.clear()


def test_product_list_starts_empty():
    response = client.get("/products")
    assert response.status_code == 200
    assert response.json() == []


def test_create_and_read_product():
    created = client.post(
        "/products",
        json={"name": "Test Hoodie", "category": "Essential", "price": 4999},
    )
    assert created.status_code == 201
    product = created.json()
    assert product["id"] == 1
    assert product["name"] == "Test Hoodie"

    listed = client.get("/products")
    assert [p["name"] for p in listed.json()] == ["Test Hoodie"]

    detail = client.get("/products/1")
    assert detail.status_code == 200
    assert detail.json()["category"] == "Essential"


