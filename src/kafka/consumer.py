import json
import os
from confluent_kafka import Consumer

TOPICS = ["products", "customers", "carts", "order-events"]

def run_consumer():
    config = {
        "bootstrap.servers": "localhost:9092",
        "group.id": "shopstream-local-consumer",
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,
    }
    consumer = Consumer(config)
    consumer.subscribe(TOPICS)
    os.makedirs("output", exist_ok=True)
    files = {t: open(f"output/{t}.json", "a", encoding="utf-8") for t in TOPICS}
    counts = {t: 0 for t in TOPICS}
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print(f"Consumer error: {msg.error()}")
                continue
            topic = msg.topic()
            files[topic].write(msg.value().decode("utf-8") + "\n")
            files[topic].flush()
            counts[topic] += 1
            consumer.commit(msg)
            print(f"{topic}: {counts[topic]}")
    except KeyboardInterrupt:
        print(f"Stopped. Counts: {counts}")
    finally:
        for f in files.values():
            f.close()
        consumer.close()

if __name__ == "__main__":
    run_consumer()