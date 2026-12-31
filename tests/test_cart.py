import pytest
from fastapi.testclient import TestClient

from app import cart, catalog
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def empty_store():
    catalog.clear()
    cart.clear()
    yield
    catalog.clear()
    cart.clear()


def make_product(price=100):
    return client.post(
        "/products",
        json={"name": "Test Hoodie", "category": "Essential", "price": price},
    ).json()


def test_cart_starts_empty():
    response = client.get("/cart")
    assert response.status_code == 200
    assert response.json() == {"items": [], "item_count": 0, "total": 0}


def test_add_item_and_total():
    product = make_product(price=250)
    response = client.post(
        "/cart/items", json={"product_id": product["id"], "quantity": 2}
    )
    assert response.status_code == 201
    body = response.json()
    assert body["item_count"] == 2
    assert body["total"] == 500
    assert body["items"][0]["line_total"] == 500


def test_adding_same_product_merges_quantity():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"]})
    response = client.post(
        "/cart/items", json={"product_id": product["id"], "quantity": 2}
    )
    body = response.json()
    assert len(body["items"]) == 1
    assert body["items"][0]["quantity"] == 3
    assert body["total"] == 300


def test_unknown_product_and_bad_quantity_are_rejected():
    missing = client.post("/cart/items", json={"product_id": 999})
    assert missing.status_code == 404

    product = make_product()
    bad = client.post(
        "/cart/items", json={"product_id": product["id"], "quantity": 0}
    )
    assert bad.status_code == 422
    assert client.get("/cart").json()["items"] == []


def test_remove_item_and_remove_missing():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"]})

    removed = client.delete(f"/cart/items/{product['id']}")
    assert removed.status_code == 200
    assert removed.json()["total"] == 0

    missing = client.delete(f"/cart/items/{product['id']}")
    assert missing.status_code == 404


def test_deleted_product_leaves_the_cart():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"], "quantity": 2})
    client.delete(f"/products/{product['id']}")

    body = client.get("/cart").json()
    assert body == {"items": [], "item_count": 0, "total": 0}


def test_change_quantity_updates_total():
    product = make_product(price=250)
    client.post("/cart/items", json={"product_id": product["id"], "quantity": 2})

    response = client.patch(
        f"/cart/items/{product['id']}", json={"quantity": 5}
    )
    assert response.status_code == 200
    body = response.json()
    assert body["items"][0]["quantity"] == 5
    assert body["item_count"] == 5
    assert body["total"] == 1250


def test_change_quantity_errors():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"]})

    zero = client.patch(f"/cart/items/{product['id']}", json={"quantity": 0})
    assert zero.status_code == 422

    missing = client.patch("/cart/items/999", json={"quantity": 2})
    assert missing.status_code == 404
    assert client.get("/cart").json()["item_count"] == 1


def test_clear_cart_empties_everything():
    first = make_product()
    second = client.post(
        "/products",
        json={"name": "Second Hoodie", "category": "Oversized", "price": 300},
    ).json()
    client.post("/cart/items", json={"product_id": first["id"], "quantity": 2})
    client.post("/cart/items", json={"product_id": second["id"]})

    response = client.delete("/cart")
    assert response.status_code == 200
    assert response.json() == {"items": [], "item_count": 0, "total": 0}
