import csv
import json
import time
from kafka import KafkaProducer

BROKER = "localhost:9092"
TOPIC = "sales"

producer = KafkaProducer(
    bootstrap_servers=[BROKER],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

with open("data/sales.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["quantity"] = int(row["quantity"])
        row["unit_price"] = float(row["unit_price"])
        row["revenue"] = float(row["revenue"])
        producer.send(TOPIC, value=row)
        print("Sent:", row)
        time.sleep(0.3)

producer.flush()
producer.close()
print("Producer finished.")
