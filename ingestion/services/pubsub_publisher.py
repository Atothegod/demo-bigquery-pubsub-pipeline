from google.cloud import pubsub_v1
import json

PROJECT_ID = "dsi320-492112"
TOPIC_ID = "transactions-topic"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)


def publish_event(row: dict):
    future = publisher.publish(
        topic_path,
        json.dumps(row).encode("utf-8")
    )
    
    try:
        message_id = future.result() 
        print("Published:", message_id, row)
    except Exception as e:
        print("Publish failed:", e)