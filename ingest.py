import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "key.json"

import time
import random
import uuid
from datetime import datetime, UTC
from faker import Faker
from google.cloud import bigquery 
from google.api_core.exceptions import NotFound
fake = Faker()

client = bigquery.Client()

TABLE_ID = "dsi320-492112.raw_layer.raw"

PROVINCES = ["Bangkok", "Chiang Mai", "Phuket", "Chonburi"]
DEVICES = ["mobile", "desktop", "tablet"]

def safe_insert(row):
    for i in range(3):
        try:
            errors = client.insert_rows_json(TABLE_ID, [row])
            if errors:
                print("❌ Error:", errors)
            else:
                print("✅ Inserted:", row)
            return
        except NotFound:
            print(f"⚠️ Retry {i+1} (table not ready)")
            time.sleep(2)

    print("❌ Failed after retries")

def generate_transaction():
    is_anomaly = random.random() < 0.3

    amount = random.randint(50000, 100000) if is_anomaly else random.randint(100, 2000)

    return {
        "event_id": str(uuid.uuid4()),
        "user_id": f"U{random.randint(1, 30):03}",
        "timestamp": datetime.now(UTC).strftime("%Y-%m-%d"),
        "amount": amount,
        "province": random.choice(PROVINCES),
        "device_type": random.choice(DEVICES),
        "is_new_device": random.choice([True, False]),
        "hour": random.randint(0, 23)
    }

def main():
    print("Streaming started...")
    while True:
        txn = generate_transaction()
        safe_insert(txn)
        time.sleep(random.randint(1, 3))

if __name__ == "__main__":
    main()
