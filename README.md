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
