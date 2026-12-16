# Travel Booking Data Pipeline (Portfolio Project)

A small, original travel-data ETL project for practicing data engineering and product ownership concepts. Uses fictional sample data, not Amadeus or Dell data.

## What it does
1. Extract booking and payment CSV records.
2. Validate required fields and payment amounts.
3. Deduplicate bookings by booking_id.
4. Join bookings to payments.
5. Load clean booking-level revenue data and a destination revenue report.

## Run locally
Requires Python 3.9+; no third-party dependencies.

```bash
python src/pipeline.py
python -m unittest discover -s tests -v
```

Output appears under `output/` (ignored by Git).

## Product Owner angle
**User story:** As a travel analytics user, I want validated revenue by destination so I can compare markets.

**Acceptance criteria:**
- Duplicate booking IDs appear once in output.
- Records without valid payments are excluded and counted.
- Destination revenue equals the sum of included booking payments.
- Re-running with the same input produces identical output.

**Success metrics:** valid booking rate, unmatched payment count, duplicate booking count, destination revenue.

## Next upgrades
- Week 1: add SQLite staging and SQL aggregation queries.
- Week 2: rewrite transforms using PySpark DataFrames and test joins, nulls, and partitions.
- Week 3: add Kafka event ingestion and a local streaming consumer.
- Week 4: deploy to Azure Databricks (if available), add Delta tables and job monitoring.

## Publish to your personal GitHub
Create a new **public** repository named `travel-booking-data-pipeline`. From the extracted folder:

```bash
git init
git add .
git commit -m "Build initial travel booking ETL pipeline"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/travel-booking-data-pipeline.git
git push -u origin main
```

Never commit credentials, company logs, customer data, or proprietary code.
