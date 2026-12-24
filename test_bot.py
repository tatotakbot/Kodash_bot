import unittest
from unittest.mock import patch

from bot import TelegramBot


class TelegramBotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bot = TelegramBot("test-token")

    def capture_response(self, text: str, chat_id: int = 42) -> dict:
        sent = {}

        def send_message(sent_chat_id: int, response: str) -> dict:
            sent.update(chat_id=sent_chat_id, text=response)
            return {"ok": True}

        self.bot.send_message = send_message
        self.bot.handle_message({"chat": {"id": chat_id}, "text": text})
        return sent

    def test_handle_start_sends_welcome(self) -> None:
        sent = self.capture_response("/start")

        self.assertEqual(sent["chat_id"], 42)
        self.assertIn("خوش آمدید", sent["text"])

    def test_handle_echo_returns_text(self) -> None:
        sent = self.capture_response("/echo سلام")

        self.assertEqual(sent["text"], "سلام")

    def test_handle_unknown_command_shows_help_hint(self) -> None:
        sent = self.capture_response("/unknown")

        self.assertIn("/help", sent["text"])

    def test_command_with_bot_username_is_recognized(self) -> None:
        sent = self.capture_response("/echo@KhodashBot سلام")

        self.assertEqual(sent["text"], "سلام")

    def test_id_returns_chat_id(self) -> None:
        sent = self.capture_response("/id", chat_id=12345)

        self.assertIn("12345", sent["text"])

    def test_roll_returns_a_number_from_one_to_six(self) -> None:
        with patch("bot.random.randint", return_value=4):
            sent = self.capture_response("/roll")

        self.assertIn("4", sent["text"])

    def test_time_uses_utc_label(self) -> None:
        sent = self.capture_response("/time")

        self.assertIn("UTC", sent["text"])


if __name__ == "__main__":
    unittest.main()
