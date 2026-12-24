import json
import logging
import os
import time
import urllib.error
import urllib.parse
import urllib.request


API_BASE = "https://api.telegram.org"
POLL_TIMEOUT_SECONDS = 30


class TelegramBot:
    def __init__(self, token: str) -> None:
        self.token = token
        self.api_url = f"{API_BASE}/bot{token}"
        self.next_update_offset = 0

    def call(self, method: str, parameters: dict | None = None) -> dict:
        url = f"{self.api_url}/{method}"
        data = None
        headers = {}

        if parameters:
            encoded = urllib.parse.urlencode(parameters).encode("utf-8")
            data = encoded
            headers["Content-Type"] = "application/x-www-form-urlencoded"

        request = urllib.request.Request(url, data=data, headers=headers)
        with urllib.request.urlopen(request, timeout=POLL_TIMEOUT_SECONDS + 10) as response:
            payload = json.loads(response.read().decode("utf-8"))

        if not payload.get("ok"):
            raise RuntimeError(payload.get("description", "Telegram API request failed"))
        return payload

    def send_message(self, chat_id: int, text: str) -> dict:
        return self.call("sendMessage", {"chat_id": chat_id, "text": text})

    def get_updates(self) -> list[dict]:
        payload = self.call(
            "getUpdates",
            {
                "offset": self.next_update_offset,
                "timeout": POLL_TIMEOUT_SECONDS,
                "allowed_updates": json.dumps(["message"]),
            },
        )
        return payload.get("result", [])

    def handle_message(self, message: dict) -> None:
        chat = message.get("chat", {})
        chat_id = chat.get("id")
        text = str(message.get("text", "")).strip()

        if chat_id is None:
            return

        if text == "/start":
            response = (
                "سلام! به KhodashBot خوش آمدید.\n"
                "برای دیدن دستورات از /help استفاده کنید."
            )
        elif text == "/help":
            response = (
                "دستورات KhodashBot:\n"
                "/start - شروع گفتگو\n"
                "/help - راهنمای دستورات\n"
                "/about - درباره ربات\n"
                "/echo متن - تکرار متن"
            )
        elif text == "/about":
            response = "KhodashBot یک ربات ساده و قابل گسترش تلگرام است."
        elif text.startswith("/echo"):
            echoed_text = text.removeprefix("/echo").strip()
            response = echoed_text or "لطفاً متنی بعد از /echo بنویسید."
        elif text.startswith("/"):
            response = "این دستور شناخته نشد. برای فهرست دستورات /help را بفرستید."
        else:
            response = "پیام شما دریافت شد."

        self.send_message(chat_id, response)

    def run(self) -> None:
        logging.info("KhodashBot started")
        while True:
            try:
                updates = self.get_updates()
                for update in updates:
                    update_id = update["update_id"]
                    self.next_update_offset = max(self.next_update_offset, update_id + 1)
                    message = update.get("message")
                    if message:
                        self.handle_message(message)
            except urllib.error.URLError as error:
                logging.warning("Network error: %s", error)
                time.sleep(5)
            except (TimeoutError, json.JSONDecodeError) as error:
                logging.warning("Telegram request timed out or returned invalid data: %s", error)
                time.sleep(5)


def main() -> None:
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO").upper(),
        format="%(asctime)s %(levelname)s %(message)s",
    )

    token = os.getenv("KHODASH_BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "KHODASH_BOT_TOKEN تنظیم نشده است. "
            "توکن ربات تلگرام را در متغیر محیطی قرار دهید."
        )

    TelegramBot(token).run()


if __name__ == "__main__":
    main()
