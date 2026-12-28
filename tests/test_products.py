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


def test_unknown_category_is_rejected():
    response = client.post(
        "/products",
        json={"name": "Test Hoodie", "category": "Shoes", "price": 4999},
    )
    assert response.status_code == 422


def test_blank_name_and_bad_price_are_rejected():
    blank = client.post(
        "/products",
        json={"name": "   ", "category": "Essential", "price": 4999},
    )
    assert blank.status_code == 422

    bad_price = client.post(
        "/products",
        json={"name": "Test Hoodie", "category": "Essential", "price": 0},
    )
    assert bad_price.status_code == 422


def test_filter_by_category_and_missing_product():
    client.post(
        "/products",
        json={"name": "A", "category": "Essential", "price": 100},
    )
    client.post(
        "/products",
        json={"name": "B", "category": "Signature", "price": 200},
    )
    filtered = client.get("/products", params={"category": "Signature"})
    assert [p["name"] for p in filtered.json()] == ["B"]

    missing = client.get("/products/999")
    assert missing.status_code == 404
