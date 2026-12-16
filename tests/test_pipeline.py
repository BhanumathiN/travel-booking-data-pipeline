import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pipeline import transform, aggregate

class PipelineTests(unittest.TestCase):
    def test_deduplication_and_invalid_payment(self):
        bookings = [
            {"booking_id": "A", "destination": "Delhi"},
            {"booking_id": "A", "destination": "Delhi"},
            {"booking_id": "B", "destination": "Mumbai"},
        ]
        payments = [{"booking_id": "A", "amount": "100"}, {"booking_id": "B", "amount": "-1"}]
        rows, stats = transform(bookings, payments)
        self.assertEqual(rows, [{"booking_id": "A", "destination": "Delhi", "revenue": 100}])
        self.assertEqual(stats["duplicate_bookings"], 1)
        self.assertEqual(stats["unmatched_or_invalid_payments"], 1)
    def test_aggregation(self):
        self.assertEqual(aggregate([{"destination": "Delhi", "revenue": 50}, {"destination": "Delhi", "revenue": 75}]), [{"destination": "Delhi", "revenue": 125}])

if __name__ == "__main__":
    unittest.main()
