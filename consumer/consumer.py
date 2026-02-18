from kafka import KafkaConsumer
import json
import time

time.sleep(15)

consumer = KafkaConsumer(
    'kafka-etl-example',
    bootstrap_servers='kafka:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

def transform(record):
    record["amount_with_tax"] = round(record["amount"]*1.1, 2)
    return record

for message in consumer:
    data = message.value
    transformed = transform(data)

    print(f"Consumed + transformed: {transformed}", flush=True)