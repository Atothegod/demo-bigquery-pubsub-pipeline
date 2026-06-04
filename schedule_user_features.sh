#!/bin/bash

export GOOGLE_APPLICATION_CREDENTIALS="key.json"

EXISTING=$(bq ls --transfer_config \
  --location=asia-southeast3 \
  --format=json | jq -r '.[].displayName' | grep "^refresh_user_features$")

if [ -z "$EXISTING" ]; then
  echo "Creating scheduled query..."

  bq query \
    --use_legacy_sql=false \
    --location=asia-southeast3 \
    --destination_table=dsi320-492112:processed_layer.user_features \
    --replace=true \
    --schedule="every 5 minutes" \
    --display_name="refresh_user_features" \
  'SELECT
    user_id,
    AVG(amount) AS avg_spend,
    STDDEV(amount) AS std_spend,
    COUNT(*) AS txn_count
  FROM `dsi320-492112.raw_layer.raw`
  GROUP BY user_id'
else
  echo "Scheduled query already exists. Skipping..."
fi