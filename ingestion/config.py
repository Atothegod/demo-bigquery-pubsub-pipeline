import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials/key.json"

TABLE_ID = "dsi320-492112.raw_layer.raw"


PROJECT_ID = "dsi320-492112"
TOPIC_ID = "transactions-topic"

PROVINCES = ["Bangkok", "Chiang Mai", "Phuket", "Chonburi"]
DEVICES = ["mobile", "desktop", "tablet"]