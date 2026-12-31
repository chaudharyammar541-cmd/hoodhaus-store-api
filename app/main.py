from fastapi import FastAPI, HTTPException

from app import cart, catalog
from app.models import (
    CATEGORIES,
    Cart,
    CartItemAdd,
    CartItemUpdate,
    Product,
    ProductCreate,
    ProductUpdate,
)

app = FastAPI(title="HOODHAUS Store API", version="0.5.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def root():
    return {
        "name": "HOODHAUS Store API",
        "message": "Practice store API. No real orders or payments.",
    }


@app.get("/categories")
def categories():
    return {"categories": CATEGORIES}


@app.post("/products", response_model=Product, status_code=201)
def create_product(data: ProductCreate):
    return catalog.add_product(data)


@app.get("/products", response_model=list[Product])
def products(category: str | None = None):
    return catalog.list_products(category)


@app.get("/products/{product_id}", response_model=Product)
def product_detail(product_id: int):
    product = catalog.get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.patch("/products/{product_id}", response_model=Product)
def update_product(product_id: int, data: ProductUpdate):
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=422, detail="Send at least one field to update")
    product = catalog.update_product(product_id, changes)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):
    if not catalog.delete_product(product_id):
        raise HTTPException(status_code=404, detail="Product not found")
    return None


@app.get("/cart", response_model=Cart)
def view_cart():
    return cart.view_cart()


@app.post("/cart/items", response_model=Cart, status_code=201)
def add_cart_item(data: CartItemAdd):
    result = cart.add_item(data.product_id, data.quantity)
    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return result


@app.delete("/cart/items/{product_id}", response_model=Cart)
def remove_cart_item(product_id: int):
    if not cart.remove_item(product_id):
        raise HTTPException(status_code=404, detail="Cart item not found")
    return cart.view_cart()


@app.patch("/cart/items/{product_id}", response_model=Cart)
def change_cart_quantity(product_id: int, data: CartItemUpdate):
    result = cart.set_quantity(product_id, data.quantity)
    if result is None:
        raise HTTPException(status_code=404, detail="Cart item not found")
    return result


@app.delete("/cart", response_model=Cart)
def clear_cart():
    return cart.clear_cart()
