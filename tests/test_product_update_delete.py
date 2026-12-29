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


def make_product():
    return client.post(
        "/products",
        json={"name": "Test Hoodie", "category": "Essential", "price": 4999},
    ).json()


def test_update_only_the_price():
    make_product()
    response = client.patch("/products/1", json={"price": 5499})
    assert response.status_code == 200
    assert response.json()["price"] == 5499
    assert response.json()["name"] == "Test Hoodie"


def test_bad_update_is_rejected_and_original_kept():
    make_product()
    assert client.patch("/products/1", json={"category": "Shoes"}).status_code == 422
    assert client.patch("/products/1", json={"price": 0}).status_code == 422
    assert client.get("/products/1").json()["category"] == "Essential"


def test_empty_and_missing_update():
    make_product()
    assert client.patch("/products/1", json={}).status_code == 422
    assert client.patch("/products/999", json={"price": 1}).status_code == 404


def test_delete_then_it_is_gone():
    make_product()
    assert client.delete("/products/1").status_code == 204
    assert client.get("/products/1").status_code == 404
    assert client.get("/products").json() == []


def test_delete_missing_product():
    assert client.delete("/products/999").status_code == 404


def test_update_category_and_description_only():
    make_product()
    response = client.patch(
        "/products/1",
        json={"category": "Oversized", "description": "Relaxed fit"},
    )
    assert response.status_code == 200
    assert response.json()["category"] == "Oversized"
    assert response.json()["description"] == "Relaxed fit"
    assert response.json()["name"] == "Test Hoodie"
    assert response.json()["price"] == 4999


def test_delete_one_product_keeps_the_other():
    make_product()
    client.post(
        "/products",
        json={"name": "Second Hoodie", "category": "Graphic", "price": 5999},
    )
    assert client.delete("/products/1").status_code == 204
    remaining = client.get("/products").json()
    assert [product["id"] for product in remaining] == [2]
    assert client.get("/products/2").json()["name"] == "Second Hoodie"
