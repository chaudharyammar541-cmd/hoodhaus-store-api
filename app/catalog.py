from app.models import Product, ProductCreate

# In-memory for now; a database comes in a later day. Starts empty on
# purpose, so no product or price is invented.
_products: list[Product] = []
_next_id = 1


def add_product(data: ProductCreate) -> Product:
    global _next_id
    product = Product(id=_next_id, **data.model_dump())
    _next_id += 1
    _products.append(product)
    return product


def list_products(category: str | None = None) -> list[Product]:
    if category is None:
        return list(_products)
    return [p for p in _products if p.category == category]


def get_product(product_id: int) -> Product | None:
    for product in _products:
        if product.id == product_id:
            return product
    return None


def clear() -> None:
    global _next_id
    _products.clear()
    _next_id = 1


def update_product(product_id: int, changes: dict) -> Product | None:
    for index, product in enumerate(_products):
        if product.id == product_id:
            updated = product.model_copy(update=changes)
            _products[index] = updated
            return updated
    return None


def delete_product(product_id: int) -> bool:
    for index, product in enumerate(_products):
        if product.id == product_id:
            del _products[index]
            return True
    return False
