import tempfile
import unittest
from pathlib import Path

from expenses import ExpenseTracker


class TestTracker(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.tracker = ExpenseTracker(Path(self.tmp.name) / "test.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_and_total(self):
        self.tracker.add(50, "Food")
        self.tracker.add(30, "Food")
        self.assertEqual(self.tracker.total(), 80)

    def test_delete(self):
        e = self.tracker.add(50, "Food")
        self.assertTrue(self.tracker.delete(e["id"]))
        self.assertEqual(self.tracker.expenses, [])

    def test_delete_missing_id(self):
        self.assertFalse(self.tracker.delete(99))

    def test_category_totals(self):
        self.tracker.add(50, "Food")
        self.tracker.add(120, "Travel")
        self.assertEqual(self.tracker.category_totals(), {"Travel": 120, "Food": 50})


if __name__ == "__main__":
    unittest.main()