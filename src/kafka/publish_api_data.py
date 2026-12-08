from src.api.api_client import APIClient
from src.kafka.producer import publish_message, flush_messages

def publish_products():
    client = APIClient()
    products = client.get_all("products", "products")
    print(f"Products extracted: {len(products)}")
    for product in products:
        publish_message("products", product, product["id"])

def publish_customers():
    client = APIClient()
    customers = client.get_all("users", "users")
    print(f"Customers extracted: {len(customers)}")
    for customer in customers:
        publish_message("customers", customer, customer["id"])

def publish_carts():
    client = APIClient()
    carts = client.get_all("carts", "carts")
    print(f"Carts extracted: {len(carts)}")
    for cart in carts:
        publish_message("carts", cart, cart["id"])

if __name__ == "__main__":
    publish_products()
    publish_customers()
    publish_carts()
    flush_messages()
    print("API data publishing completed")