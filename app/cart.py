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


def view_cart() -> Cart:
    items = []
    for product_id, quantity in list(_quantities.items()):
        product = catalog.get_product(product_id)
        if product is None:
            continue
        items.append(
            CartItem(
                product_id=product.id,
                name=product.name,
                unit_price=product.price,
                quantity=quantity,
                line_total=round(product.price * quantity, 2),
            )
        )
    return Cart(
        items=items,
        item_count=sum(item.quantity for item in items),
        total=round(sum(item.line_total for item in items), 2),
    )
