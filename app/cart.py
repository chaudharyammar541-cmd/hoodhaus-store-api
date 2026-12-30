from app import catalog
from app.models import Cart, CartItem

# One practice cart in memory. No account, order or payment yet, and it
# only ever holds products that already exist in the catalog.
_quantities: dict[int, int] = {}


def add_item(product_id: int, quantity: int) -> Cart | None:
    if catalog.get_product(product_id) is None:
        return None
    _quantities[product_id] = _quantities.get(product_id, 0) + quantity
    return view_cart()


def clear() -> None:
    _quantities.clear()
