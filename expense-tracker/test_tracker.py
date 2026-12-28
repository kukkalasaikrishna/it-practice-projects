import unittest
from tracker import connect, to_paise, add_expense, summary

class TrackerTests(unittest.TestCase):
    def test_exact_currency(self):
        self.assertEqual(to_paise("12.35"), 1235)

    def test_invalid_amounts(self):
        for value in ("0", "-1", "1.001", "NaN", "not money"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    to_paise(value)

    def test_grouped_summary(self):
        db = connect(":memory:")
        try:
            add_expense(db, "2026-01-01", "Travel", "40.50")
            add_expense(db, "2026-01-02", "Travel", "9.50")
            add_expense(db, "2026-01-03", "Books", "100")
            self.assertEqual(summary(db), [("Books", 10000), ("Travel", 5000)])
        finally:
            db.close()

    def test_invalid_date(self):
        db = connect(":memory:")
        try:
            with self.assertRaises(ValueError):
                add_expense(db, "not-a-date", "Travel", "10")
        finally:
            db.close()

if __name__ == "__main__":
    unittest.main()
