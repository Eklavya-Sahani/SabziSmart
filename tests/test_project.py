import unittest
from datetime import date
from src.analyzer import summarize, recommend_purchases

class SabziSmartTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"date": date(2026, 12, 1), "vegetable": "Tomato", "purchased_kg": 10, "sold_kg": 8, "unsold_kg": 2, "purchase_price_per_kg": 20, "selling_price_per_kg": 30},
            {"date": date(2026, 12, 2), "vegetable": "Tomato", "purchased_kg": 10, "sold_kg": 9, "unsold_kg": 1, "purchase_price_per_kg": 20, "selling_price_per_kg": 30},
            {"date": date(2026, 12, 3), "vegetable": "Tomato", "purchased_kg": 10, "sold_kg": 7, "unsold_kg": 3, "purchase_price_per_kg": 20, "selling_price_per_kg": 30},
        ]

    def test_summary_totals(self):
        result = summarize(self.rows)["Tomato"]
        self.assertEqual(result["purchased"], 30)
        self.assertEqual(result["sold"], 24)
        self.assertEqual(result["unsold"], 6)

    def test_recommendation_accounts_for_leftover(self):
        result = recommend_purchases(self.rows, 0)["Tomato"]
        self.assertAlmostEqual(result["average_daily_sales"], 8)
        self.assertAlmostEqual(result["recommended_kg"], 5)

    def test_invalid_buffer(self):
        with self.assertRaises(ValueError):
            recommend_purchases(self.rows, 1.5)

if __name__ == "__main__":
    unittest.main()
