import time
from google.api_core.exceptions import NotFound

def execute_with_retry(func, retries=3, delay=2):
    for i in range(retries):
        try:
            return func()
        except NotFound:
            print(f"⚠️ Retry {i+1} (resource not ready)")
            time.sleep(delay)
    print("❌ Failed after retries")