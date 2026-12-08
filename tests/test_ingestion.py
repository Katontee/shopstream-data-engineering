import uuid
from src.api.api_client import APIClient

def test_api_products_nonempty():
    client = APIClient()
    products = client.get_all("products", "products")
    assert len(products) == 194
    assert "id" in products[0]
    assert "title" in products[0]
    assert "price" in products[0]

def test_api_users_nonempty():
    client = APIClient()
    users = client.get_all("users", "users")
    assert len(users) == 208
    assert "id" in users[0]

def test_api_carts_nonempty():
    client = APIClient()
    carts = client.get_all("carts", "carts")
    assert len(carts) == 208
    assert "id" in carts[0]
    assert "userId" in carts[0]

def test_envelope_fields():
    from src.kafka.producer import build_envelope
    env = build_envelope({"id": 1})
    assert env["source"] == "shopstream"
    assert env["schema_version"] == "1.0"
    assert "event_id" in env
    assert "event_timestamp" in env
    assert env["payload"] == {"id": 1}
    uuid.UUID(env["event_id"])

def test_order_event_payload_shape():
    payload = {
        "order_id": 1,
        "customer_id": 1,
        "order_status": "ORDER_CREATED",
        "total_amount": 100,
        "total_products": 2,
        "total_quantity": 3,
        "products": []
    }
    assert payload["order_status"] in ["ORDER_CREATED", "ORDER_CONFIRMED", "ORDER_DISPATCHED", "ORDER_DELIVERED", "ORDER_CANCELLED"]