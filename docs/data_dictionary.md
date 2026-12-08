# Data Dictionary - Ingestion

## products
- id: int, product id, key
- title: string
- price: number, DummyJSON price in USD, NOT ZAR, no conversion applied
- category, brand, stock, rating, description

## customers (from /users)
- id: int, customer id, key
- firstName, lastName, email, phone
- address, age, gender

## carts (from /carts)
- id: int, cart id, key
- userId: int, customer id
- total, totalProducts, totalQuantity
- products: array of {id, title, price, quantity, total}

## order-events (SIMULATED - NOT real transactions)
Generated from carts for testing.
- order_id = cart id, key
- customer_id = cart userId
- order_status: ORDER_CREATED, ORDER_CONFIRMED, ORDER_DISPATCHED, ORDER_DELIVERED, ORDER_CANCELLED
- total_amount, total_products, total_quantity, products

## Envelope (all topics)
- event_id: uuid4
- event_timestamp: UTC ISO
- source: shopstream
- schema_version: 1.0
- payload: original record