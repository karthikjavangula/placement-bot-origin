import json

FILTER_FILE = "app/storage/filter.json"


def load_filter():
    with open(FILTER_FILE, "r") as f:
        return json.load(f)


def passes_basic_filter(email_text: str) -> bool:
    config = load_filter()
    text = email_text.lower()

    # Blocked keywords → immediately reject
    for word in config["blocked_keywords"]:
        if word.lower() in text:
            return False

    # Required keywords → at least one must exist
    for word in config["required_keywords"]:
        if word.lower() in text:
            return True

    return True
