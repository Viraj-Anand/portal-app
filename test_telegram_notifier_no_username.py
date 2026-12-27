import unittest
from unittest.mock import patch

from notifier.whatsapp import TelegramNotifier


class TelegramNoUsernameTests(unittest.TestCase):
    def test_no_recipient_returns_false_without_http(self):
        for to in (None, ""):
            with self.subTest(to=to), \
                 patch("notifier.whatsapp.requests.get") as g, \
                 patch("notifier.whatsapp.requests.post") as p:
                n = TelegramNotifier(callmebot_username=None)
                self.assertFalse(n.send_message(to, "hi"))
                g.assert_not_called()
                p.assert_not_called()

    def test_username_still_sent(self):
        with patch("notifier.whatsapp.requests.get") as g:
            g.return_value.status_code = 200
            self.assertTrue(TelegramNotifier(callmebot_username="@alice").send_message(None, "hi"))
            self.assertIn("user=@alice", g.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
