from kafka import KafkaProducer
from uuid import uuid4
import json
import time
import random



time.sleep(20)

while True:
    try:
        producer = KafkaProducer(
            bootstrap_servers = 'kafka:9092',
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )

        data = {
            "user_id": str(uuid4()),
            "event": "purchase",
            "amount": random.randint(10, 500)
        }

        print(f"Sending: {data}", flush=True)
        producer.send('kafka-etl-example', value=data)
        time.sleep(2)
    
    except:
        print("Waiting for Kafka...")
        time.sleep(5)
