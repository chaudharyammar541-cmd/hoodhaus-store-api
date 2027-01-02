from fastapi.testclient import TestClient

from app import catalog, cart
from app.database import engine, init_db
from app.main import app

client = TestClient(app)


def setup_function():
    catalog.clear()
    cart.clear()


def make_product():
    return client.post(
        "/products",
        json={"name": "Essential Hoodie", "category": "Essential", "price": 49.0},
    ).json()


def test_cart_survives_restart():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"], "quantity": 2})
    # Simulate an app restart: drop connections and initialise again.
    engine.dispose()
    init_db()
    data = client.get("/cart").json()
    assert data["item_count"] == 2
    assert data["total"] == 98.0


def test_quantity_change_and_clear_hit_database():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"], "quantity": 1})
    client.patch(f"/cart/items/{product['id']}", json={"quantity": 3})
    engine.dispose()
    init_db()
    assert client.get("/cart").json()["item_count"] == 3
    client.delete("/cart")
    engine.dispose()
    init_db()
    assert client.get("/cart").json()["item_count"] == 0


def test_remove_line_hits_database():
    product = make_product()
    client.post("/cart/items", json={"product_id": product["id"], "quantity": 1})
    client.delete(f"/cart/items/{product['id']}")
    engine.dispose()
    init_db()
    assert client.get("/cart").json()["item_count"] == 0
