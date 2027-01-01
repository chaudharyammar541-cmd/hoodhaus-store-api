from sqlalchemy import delete, inspect, select, text

from app.database import SessionLocal, engine, init_db
from app.db_models import ProductRow
from app.models import Product, ProductCreate

# Products now live in the database, so they survive an app restart.
# The list still starts empty: no product or price is invented.
init_db()


def _to_product(row: ProductRow) -> Product:
    return Product(
        id=row.id,
        name=row.name,
        category=row.category,
        price=row.price,
        description=row.description,
    )


def add_product(data: ProductCreate) -> Product:
    with SessionLocal() as session:
        row = ProductRow(**data.model_dump())
        session.add(row)
        session.commit()
        session.refresh(row)
        return _to_product(row)


def list_products(category: str | None = None) -> list[Product]:
    with SessionLocal() as session:
        query = select(ProductRow).order_by(ProductRow.id)
        if category is not None:
            query = query.where(ProductRow.category == category)
        return [_to_product(row) for row in session.scalars(query)]


def get_product(product_id: int) -> Product | None:
    with SessionLocal() as session:
        row = session.get(ProductRow, product_id)
        return _to_product(row) if row is not None else None


def update_product(product_id: int, changes: dict) -> Product | None:
    with SessionLocal() as session:
        row = session.get(ProductRow, product_id)
        if row is None:
            return None
        for field, value in changes.items():
            setattr(row, field, value)
        session.commit()
        session.refresh(row)
        return _to_product(row)


def delete_product(product_id: int) -> bool:
    with SessionLocal() as session:
        row = session.get(ProductRow, product_id)
        if row is None:
            return False
        session.delete(row)
        session.commit()
        return True


def clear() -> None:
    # Test helper: empty the table and restart ids from 1.
    with SessionLocal() as session:
        session.execute(delete(ProductRow))
        session.commit()
    if engine.dialect.name == "sqlite" and inspect(engine).has_table("sqlite_sequence"):
        with engine.begin() as connection:
            connection.execute(
                text("DELETE FROM sqlite_sequence WHERE name='products'")
            )
