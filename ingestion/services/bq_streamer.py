from google.cloud import bigquery
from config import TABLE_ID
from utils.retry_handler import execute_with_retry

client = bigquery.Client()

def insert_event(row: dict):
    def _insert():
        errors = client.insert_rows_json(TABLE_ID, [row])
        if errors:
            print("❌ Error:", errors)
        else:
            print("✅ Streamed:", row)

    execute_with_retry(_insert)