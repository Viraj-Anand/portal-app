import unittest
from unittest.mock import patch

from notifier.whatsapp import CallMeBotWhatsAppNotifier, GreenApiWhatsAppNotifier


class PhoneNormalizeTests(unittest.TestCase):
    @patch("notifier.whatsapp.requests.post")
    def test_greenapi_strips_punctuation(self, post):
        post.return_value.status_code = 200
        self.assertTrue(GreenApiWhatsAppNotifier("id", "tok").send_message("(+92) 300.123-4567", "hi"))
        self.assertEqual(post.call_args.kwargs["json"]["chatId"], "923001234567@c.us")

    @patch("notifier.whatsapp.requests.post")
    def test_greenapi_blank_or_none_returns_false(self, post):
        for bad in (None, "", "  ", "()-"):
            with self.subTest(bad=bad), self.assertLogs("odocust.whatsapp", level="ERROR"):
                self.assertFalse(GreenApiWhatsAppNotifier("id", "tok").send_message(bad, "hi"))
        post.assert_not_called()

    @patch("notifier.whatsapp.requests.get")
    def test_callmebot_strips_punctuation(self, get):
        get.return_value.status_code = 200
        get.return_value.text = "success"
        self.assertTrue(CallMeBotWhatsAppNotifier("key").send_message("(+92) 300.123-4567", "hi"))
        self.assertIn("phone=923001234567&", get.call_args.args[0])

    @patch("notifier.whatsapp.requests.get")
    def test_callmebot_no_digits_returns_false(self, get):
        with self.assertLogs("odocust.whatsapp", level="ERROR"):
            self.assertFalse(CallMeBotWhatsAppNotifier("key").send_message("()", "hi"))
        get.assert_not_called()


if __name__ == "__main__":
    unittest.main()
