import os
from dotenv import load_dotenv

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
API_BASE_URL = os.getenv("API_BASE_URL", "https://dummyjson.com")
GROUP_ID = os.getenv("GROUP_ID", "shopstream-local-consumer")

# 4 Event Hub entities = 4 Kafka topics in Docker
TOPICS = {
    "products": "products",
    "customers": "customers",
    "carts": "carts",
    "order-events": "order-events",
}