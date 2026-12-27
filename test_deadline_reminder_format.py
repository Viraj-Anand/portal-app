import unittest

from core.models import AcademicActivity, ActivityType
from notifier.formatter import NotificationFormatter


def header(hours):
    act = AcademicActivity("a1", "c1", "SE", ActivityType.ASSIGNMENT, "HW 1")
    return NotificationFormatter.format_deadline_reminder(act, hours).splitlines()[0]


class DeadlineReminderHeaderTests(unittest.TestCase):
    def test_non_positive_threshold_says_due_now(self):
        for hours in (0, -3):
            with self.subTest(hours=hours):
                self.assertEqual(header(hours), "🚨 URGENT *Deadline Reminder (Due Now)*")

    def test_positive_thresholds_unchanged(self):
        self.assertEqual(header(24), "🚨 URGENT *Deadline Reminder (24h Left)*")
        self.assertEqual(header(48), "⏰ *Deadline Reminder (48h Left)*")


if __name__ == "__main__":
    unittest.main()
