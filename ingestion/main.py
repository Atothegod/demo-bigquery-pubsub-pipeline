import time
import random

from generators.transaction_engine import synthesize_event
from services.pubsub_publisher import publish_event

def run_event_pipeline():
    print("Real-time ingestion pipeline started (Pub/Sub)...")

    while True:
        event = synthesize_event()
        publish_event(event)
        time.sleep(random.randint(1, 3))


if __name__ == "__main__":
    run_event_pipeline()