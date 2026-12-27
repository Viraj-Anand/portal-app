import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock

# playwright is only needed by core.auto_auth at import time; stub it if absent.
for _m in ("playwright", "playwright.sync_api"):
    try:
        __import__(_m)
    except ImportError:
        sys.modules[_m] = MagicMock()

from core.auth import OdoCustAuth


class UpdateEnvSessionIdTests(unittest.TestCase):
    def _update(self, initial, sid):
        old = os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d)
            try:
                Path(".env").write_text(initial, encoding="utf-8")
                OdoCustAuth("https://example.invalid")._update_env_session_id(sid)
                return Path(".env").read_text(encoding="utf-8")
            finally:
                os.chdir(old)

    def test_plain_id_replaced(self):
        self.assertEqual(self._update("ODOCUST_SESSION_ID=old\n", "abc"), "ODOCUST_SESSION_ID=abc\n")

    def test_backslash_and_group_refs_written_verbatim(self):
        for sid in ("abc\\1_xyz", "abc\\g<0>_xyz"):
            with self.subTest(sid=sid):
                self.assertEqual(self._update("A=1\nODOCUST_SESSION_ID=old\n", sid),
                                 f"A=1\nODOCUST_SESSION_ID={sid}\n")


if __name__ == "__main__":
    unittest.main()
