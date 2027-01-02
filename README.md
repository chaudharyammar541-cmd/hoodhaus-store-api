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

Products are saved in a real database (SQLite file by default, set
`DATABASE_URL` for Postgres later), so they survive an app restart.
The list still starts empty. No products or prices are invented.

- `POST /cart/items` — add a product to the practice cart; adding the
  same one again increases its quantity
- `GET /cart` — cart items, item count and money total
- `PATCH /cart/items/{id}` — set a cart line's quantity directly;
  quantity 0 is rejected, remove the line instead
- `DELETE /cart/items/{id}` — remove one cart line
- `DELETE /cart` — empty the whole cart in one call

The cart is one practice cart saved in the database, linked to the
products table, so it also survives an app restart. No account, order
or payment, and it only holds products already in the catalog.

## Coming next

- Save the cart in the database too, then a live link

24 tests pass with `python -m pytest`.

## Run it locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs`.

## Try update and delete

These are example requests only, using a product you added yourself
first with `POST /products`. They are not real store products or prices.

Change only the price of product 1:

```bash
curl -X PATCH http://127.0.0.1:8000/products/1 \
  -H "Content-Type: application/json" \
  -d '{"price": 5499}'
```

Remove product 1:

```bash
curl -X DELETE http://127.0.0.1:8000/products/1
```

## Run the tests

```bash
python -m pytest
```
