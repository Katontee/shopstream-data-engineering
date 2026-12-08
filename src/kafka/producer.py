import json
import uuid
import logging
from datetime import datetime, timezone
from confluent_kafka import Producer
from config.eventhub_config import EVENTHUB_CONFIG

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("producer")

producer = Producer(EVENTHUB_CONFIG)

def delivery_report(err, msg):
    if err is not None:
        logger.error(f"Message delivery failed: {err}")
    else:
        logger.info(
            f"Delivered topic={msg.topic()} partition={msg.partition()} offset={msg.offset()}"
        )

def build_envelope(payload):
    return {
        "event_id": str(uuid.uuid4()),
        "event_timestamp": datetime.now(timezone.utc).isoformat(),
        "source": "shopstream",
        "schema_version": "1.0",
        "payload": payload
    }

def publish_message(topic, payload, key):
    event = build_envelope(payload)

    producer.produce(
        topic=topic,
        key=str(key),
        value=json.dumps(event),
        callback=delivery_report
    )
    producer.poll(0)

def flush_messages():
    remaining = producer.flush(30)
    if remaining:
        raise RuntimeError(f"{remaining} messages were not delivered")
    logger.info("Done - all messages delivered.")