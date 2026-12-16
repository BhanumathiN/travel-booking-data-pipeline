"""Small deterministic ETL using fictional travel booking records."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))

def transform(bookings, payments):
    payments_by_id = {}
    for row in payments:
        try:
            amount = int(row["amount"])
        except (ValueError, KeyError, TypeError):
            continue
        if amount >= 0:
            payments_by_id[row["booking_id"]] = amount
    seen = set()
    clean = []
    stats = {"duplicate_bookings": 0, "unmatched_or_invalid_payments": 0}
    for row in bookings:
        booking_id = row.get("booking_id", "").strip()
        destination = row.get("destination", "").strip()
        if not booking_id or not destination:
            stats["unmatched_or_invalid_payments"] += 1
            continue
        if booking_id in seen:
            stats["duplicate_bookings"] += 1
            continue
        seen.add(booking_id)
        if booking_id not in payments_by_id:
            stats["unmatched_or_invalid_payments"] += 1
            continue
        clean.append({"booking_id": booking_id, "destination": destination, "revenue": payments_by_id[booking_id]})
    return sorted(clean, key=lambda r: r["booking_id"]), stats

def aggregate(rows):
    totals = defaultdict(int)
    for row in rows:
        totals[row["destination"]] += row["revenue"]
    return [{"destination": key, "revenue": totals[key]} for key in sorted(totals)]

def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def main():
    bookings = read_csv(ROOT / "data" / "bookings.csv")
    payments = read_csv(ROOT / "data" / "payments.csv")
    clean, stats = transform(bookings, payments)
    write_csv(ROOT / "output" / "clean_bookings.csv", clean, ["booking_id", "destination", "revenue"])
    write_csv(ROOT / "output" / "destination_revenue.csv", aggregate(clean), ["destination", "revenue"])
    print(f"Processed {len(clean)} valid bookings; stats={stats}")

if __name__ == "__main__":
    main()
