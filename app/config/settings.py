import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

ATTACHMENT_SIZE_LIMIT_MB = 10
STATE_FILE = "app/storage/state.json"
ATTACHMENT_DIR = "app/storage/attachments"
