import time
import random
from src.kafka.producer import publish_message, flush_messages
from src.api.api_client import APIClient

# SIMULATED events - NOT real customer transactions
ORDER_STATUSES = ["ORDER_CREATED", "ORDER_CONFIRMED", "ORDER_DISPATCHED", "ORDER_DELIVERED"]

def generate_order_events(carts):
    for cart in carts:
        statuses = ORDER_STATUSES
        if random.random() < 0.10:
            statuses = ["ORDER_CREATED", "ORDER_CONFIRMED", "ORDER_CANCELLED"]

        for status in statuses:
            payload = {
                "order_id": cart["id"],
                "customer_id": cart["userId"],
                "order_status": status,
                "total_amount": cart["total"],
                "total_products": cart["totalProducts"],
                "total_quantity": cart["totalQuantity"],
                "products": cart["products"]
            }
            publish_message(topic="order-events", payload=payload, key=cart["id"])
            time.sleep(random.uniform(0.5, 1.5))

    if carts:
        first = carts[0]
        dup_payload = {
            "order_id": first["id"],
            "customer_id": first["userId"],
            "order_status": "ORDER_CREATED",
            "total_amount": first["total"],
            "total_products": first["totalProducts"],
            "total_quantity": first["totalQuantity"],
            "products": first["products"]
        }
        publish_message(topic="order-events", payload=dup_payload, key=first["id"])
        publish_message(topic="order-events", payload=dup_payload, key=first["id"])
        out_payload = {**dup_payload, "order_status": "ORDER_DELIVERED"}
        publish_message(topic="order-events", payload=out_payload, key=first["id"])

    flush_messages()
    print("Order events publishing completed - SIMULATED")

if __name__ == "__main__":
    client = APIClient()
    carts = client.get_all("carts", "carts")
    generate_order_events(carts)