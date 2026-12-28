from fastapi import FastAPI, HTTPException

from app import catalog
from app.models import CATEGORIES, Product, ProductCreate

app = FastAPI(title="HOODHAUS Store API")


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
