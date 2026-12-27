import tempfile
import unittest
from pathlib import Path

from core.database import Database


class UpsertCourseMarkValidationTests(unittest.TestCase):
    def setUp(self):
        self._dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._dir.cleanup)
        self.db = Database(str(Path(self._dir.name) / "t.db"))

    def test_valid_mark_saves(self):
        self.db.upsert_course_mark("c1", "SE", "Quiz 1", "quiz", 5.0, 10.0)
        self.db.upsert_course_mark("c1", "SE", "Quiz 0", "quiz", 0.0, 10.0)
        self.assertEqual(len(self.db.get_course_marks("c1")), 2)

    def test_invalid_marks_raise_and_are_not_saved(self):
        for obtained, total in ((5.0, 0.0), (5.0, -1.0), (-1.0, 10.0)):
            with self.subTest(obtained=obtained, total=total):
                with self.assertRaises(ValueError):
                    self.db.upsert_course_mark("c1", "SE", "Bad", "quiz", obtained, total)
        self.assertEqual(self.db.get_course_marks("c1"), [])


if __name__ == "__main__":
    unittest.main()
