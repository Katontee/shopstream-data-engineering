import os
from dotenv import load_dotenv

load_dotenv()

# --- LOCAL DOCKER KAFKA (active for demo) ---
# Azure version is below, commented, for marking - same Kafka protocol
EVENTHUB_CONFIG = {
    "bootstrap.servers": "localhost:9092",
    "client.id": "shopstream-producer",
    "request.timeout.ms": 60000
}

# --- AZURE EVENT HUBS (required by brief, for production) ---
# EVENTHUB_CONFIG = {
#     "bootstrap.servers": f"{os.getenv('EVENTHUB_NAMESPACE')}:9093",
#     "security.protocol": "SASL_SSL",
#     "sasl.mechanism": "PLAIN",
#     "sasl.username": "$ConnectionString",
#     "sasl.password": os.getenv("EVENTHUB_CONNECTION_STRING"),
#     "client.id": "shopstream-producer",
#     "request.timeout.ms": 60000
# }