import requests
from app.config.settings import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

BASE = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

def send_message(text):
    requests.post(
        f"{BASE}/sendMessage",
        json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": text
        }
    )

def send_file(path):
    with open(path, "rb") as f:
        requests.post(
            f"{BASE}/sendDocument",
            files={"document": f},
            data={"chat_id": TELEGRAM_CHAT_ID}
        )
