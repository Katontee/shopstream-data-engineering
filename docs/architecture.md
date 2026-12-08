# Architecture - Ingestion

## Hybrid Path
- Path A (streaming): order-events -> Databricks Structured Streaming -> Bronze
- Path B (batch fallback): products, customers, carts -> local consumer -> NDJSON in output/ -> Unity Catalog Volume -> Databricks batch -> Bronze

## Why Hybrid
Path A is correct for true streaming events. Path B is correct for reference data that is batch / slowly changing. Workspace-level Path B for all would waste streaming on static data.

## Limitations Documented (ING-34)
- Local dev uses Docker Kafka on localhost:9092, not Azure Event Hubs :9093. Production uses Event Hubs with SASL_SSL, $ConnectionString, Send+Listen only.
- On Windows, confluent-kafka native DLL blocked by Application Control policy. WSL used for local run. Code is confluent-kafka compliant.
- Topics have 2 partitions, replication 1 locally.

## Offsets / Recovery (ING-40)
- Consumer group: shopstream-local-consumer
- auto.offset.reset=earliest, enable.auto.commit=False
- Commit only after successful NDJSON write. Restart resumes from last committed offset, no loss, possible duplicates handled downstream by event_id dedup.
- Prices are USD, NOT ZAR.S