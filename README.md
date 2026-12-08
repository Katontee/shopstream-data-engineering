# ShopStream Data Engineering

Real-time e-commerce data pipeline: FakeStore API -> Kafka / Azure Event Hub -> Databricks (Bronze/Silver/Gold) -> Power BI.

## Architecture
API (products, users, carts) -> Producer (envelope + events) -> Event Hub topics -> Databricks Bronze -> Silver -> Gold -> Power BI

## Quickstart

```bash
pip install -r requirements.txt
python -m pytest tests/test_ingestion.py -v
python -m src.kafka.publish_api_data
```

## Docs
- docs/architecture.md
- docs/data_dictionary.md

## Tests
5/5 passing - API + envelope + event shape
