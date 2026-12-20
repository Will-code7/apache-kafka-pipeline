import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "sales",
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="homework4-sales-consumer",
    value_deserializer=lambda value: json.loads(value.decode("utf-8"))
)

print("Listening for sales messages. Press Ctrl+C to stop.")
try:
    for message in consumer:
        print("Received:", message.value)
except KeyboardInterrupt:
    print("Consumer stopped.")
finally:
    consumer.close()
