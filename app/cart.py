from sqlalchemy import delete, select

from app import catalog
from app.database import SessionLocal, init_db
from app.db_models import CartItemRow
from app.models import Cart, CartItem

# One practice cart, saved in the database so it survives a restart.
# No account, order or payment yet.


def add_item(product_id: int, quantity: int) -> Cart | None:
    if catalog.get_product(product_id) is None:
        return None
    init_db()
    with SessionLocal() as session:
        row = session.scalar(
            select(CartItemRow).where(CartItemRow.product_id == product_id)
        )
        if row is None:
            session.add(CartItemRow(product_id=product_id, quantity=quantity))
        else:
            row.quantity += quantity
        session.commit()
    return view_cart()


def set_quantity(product_id: int, quantity: int) -> Cart | None:
    init_db()
    with SessionLocal() as session:
        row = session.scalar(
            select(CartItemRow).where(CartItemRow.product_id == product_id)
        )
        if row is None:
            return None
        row.quantity = quantity
        session.commit()
    return view_cart()


def clear_cart() -> Cart:
    init_db()
    with SessionLocal() as session:
        session.execute(delete(CartItemRow))
        session.commit()
    return view_cart()


def remove_item(product_id: int) -> bool:
    init_db()
    with SessionLocal() as session:
        row = session.scalar(
            select(CartItemRow).where(CartItemRow.product_id == product_id)
        )
        if row is None:
            return False
        session.delete(row)
        session.commit()
    return True


def view_cart() -> Cart:
    init_db()
    items = []
    with SessionLocal() as session:
        rows = session.scalars(select(CartItemRow).order_by(CartItemRow.id)).all()
        for row in rows:
            product = catalog.get_product(row.product_id)
            if product is None:
                # The product was deleted, so its cart line goes too.
                session.delete(row)
                continue
            items.append(
                CartItem(
                    product_id=product.id,
                    name=product.name,
                    unit_price=product.price,
                    quantity=row.quantity,
                    line_total=round(product.price * row.quantity, 2),
                )
            )
        session.commit()
    return Cart(
        items=items,
        item_count=sum(item.quantity for item in items),
        total=round(sum(item.line_total for item in items), 2),
    )


def clear() -> None:
    clear_cart()
