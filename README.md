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

## Coming next

- Product model and product list
- One product by id
- Cart practice flow
- Tests for each step, then a live link

## Run it locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs`.
