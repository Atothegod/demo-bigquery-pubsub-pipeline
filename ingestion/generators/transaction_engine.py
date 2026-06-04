import random
import uuid
from datetime import datetime, UTC
from faker import Faker
from config import PROVINCES, DEVICES

fake = Faker()

def synthesize_event():
    anomaly_flag = random.random() < 0.3

    amount = (
        random.randint(50000, 100000)
        if anomaly_flag
        else random.randint(100, 2000)
    )

    return {
        "event_id": str(uuid.uuid4()),
        "user_id": f"U{random.randint(1, 30):03}",
        "timestamp": datetime.now(UTC).date().isoformat(),
        "amount": amount,
        "province": random.choice(PROVINCES),
        "device_type": random.choice(DEVICES),
        "is_new_device": random.choice([True, False]),
        "hour": random.randint(0, 23)
    }