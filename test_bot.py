import unittest

from bot import TelegramBot


class TelegramBotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bot = TelegramBot("test-token")

    def test_handle_start_sends_welcome(self) -> None:
        sent = {}

        def send_message(chat_id: int, text: str) -> dict:
            sent.update(chat_id=chat_id, text=text)
            return {"ok": True}

        self.bot.send_message = send_message
        self.bot.handle_message({"chat": {"id": 42}, "text": "/start"})

        self.assertEqual(sent["chat_id"], 42)
        self.assertIn("خوش آمدید", sent["text"])

    def test_handle_echo_returns_text(self) -> None:
        sent = {}

        def send_message(chat_id: int, text: str) -> dict:
            sent.update(chat_id=chat_id, text=text)
            return {"ok": True}

        self.bot.send_message = send_message
        self.bot.handle_message({"chat": {"id": 42}, "text": "/echo سلام"})

        self.assertEqual(sent["text"], "سلام")

    def test_handle_unknown_command_shows_help_hint(self) -> None:
        sent = {}

        def send_message(chat_id: int, text: str) -> dict:
            sent.update(chat_id=chat_id, text=text)
            return {"ok": True}

        self.bot.send_message = send_message
        self.bot.handle_message({"chat": {"id": 42}, "text": "/unknown"})

        self.assertIn("/help", sent["text"])


if __name__ == "__main__":
    unittest.main()
