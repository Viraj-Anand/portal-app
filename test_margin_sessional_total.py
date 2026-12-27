import unittest

from engine.margin_guard import MarginGuard


class SessionalTotalValidationTests(unittest.TestCase):
    def test_zero_raises(self):
        with self.assertRaises(ValueError):
            MarginGuard.compute_margin([], sessional_total=0)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            MarginGuard.compute_margin([], sessional_total=-10)

    def test_nan_raises(self):
        with self.assertRaises(ValueError):
            MarginGuard.compute_margin([], sessional_total=float("nan"))

    def test_default_still_works(self):
        result = MarginGuard.compute_margin([])
        self.assertEqual(result["remaining_sessional"], 60.0)
        self.assertEqual(result["marks_needed_for_A"], 51.0)


if __name__ == "__main__":
    unittest.main()
