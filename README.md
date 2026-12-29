# HOODHAUS Store API

A practice backend API for HOODHAUS, a premium streetwear practice store.
No real orders, payments, stock, or customer data.

Built with Python and FastAPI. This is my second flagship backend project,
after the Expense Tracker API.

## What works now

- `GET /health` — checks the API is alive
- `GET /` — short honest description of the practice store
- `GET /categories` — the six HOODHAUS collections: Essential, Oversized,
  Heavyweight, Graphic, Zip-Up, and Signature

- `POST /products` — add a product (name, one of the six categories,
  price above zero)
- `GET /products` — product list, filter with `?category=Signature`
- `GET /products/{id}` — one product, 404 if it does not exist
- `PATCH /products/{id}` — update only the fields sent (name, category,
  price, or description); an empty update is rejected and wrong input
  leaves the original product unchanged
- `DELETE /products/{id}` — remove one product, 404 if it does not exist

The product list starts empty and storage is in memory for now, so
products reset when the app restarts. No products or prices are invented.
A database is a later day.

## Coming next

- Cart practice flow
- Tests for each step, then a live link

## Run it locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs`.
