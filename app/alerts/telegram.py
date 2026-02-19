import json
import requests

from app.config.settings import TELEGRAM_BOT_TOKEN

BASE = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"
CHAT_FILE = "app/storage/chats.json"


def load_chats():
    with open(CHAT_FILE, "r") as f:
        return json.load(f)


def send_message(text):
    chats = load_chats()["subscribers"]

    for chat_id in chats:
        requests.post(
            f"{BASE}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": text
            }
        )


def send_file(path):
    chats = load_chats()["subscribers"]

    for chat_id in chats:
        with open(path, "rb") as f:
            requests.post(
                f"{BASE}/sendDocument",
                files={"document": f},
                data={"chat_id": chat_id}
            )
