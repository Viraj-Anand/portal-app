import unittest

from core.models import AcademicActivity, ActivityType
from notifier.formatter import NotificationFormatter


def _msg(desc):
    act = AcademicActivity("a1", "c1", "SE", ActivityType.ASSIGNMENT, "HW 1", description=desc)
    return NotificationFormatter.format_new_activity(act)


class DescriptionTruncationTests(unittest.TestCase):
    def test_no_space_before_ellipsis(self):
        msg = _msg("word " * 60)
        line = [l for l in msg.splitlines() if "word" in l][0]
        self.assertTrue(line.endswith("word..."))
        self.assertNotIn(" ...", line)

    def test_short_description_untouched(self):
        d = "x" * 249 + " "
        self.assertIn(d, _msg(d))

    def test_exactly_250_untouched(self):
        d = "y" * 249 + " "
        self.assertEqual(len(d), 250)
        msg = _msg(d)
        self.assertIn(d, msg)
        self.assertNotIn("...", msg)


if __name__ == "__main__":
    unittest.main()
