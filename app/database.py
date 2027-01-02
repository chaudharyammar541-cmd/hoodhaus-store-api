import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# SQLite file by default, so products and cart survive an app restart.
# DATABASE_URL can point at Postgres later without code changes.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./hoodhaus.db")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def init_db() -> None:
    from app import db_models  # noqa: F401  (registers the tables)

    Base.metadata.create_all(bind=engine)
