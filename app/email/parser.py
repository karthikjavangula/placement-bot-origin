import base64
from bs4 import BeautifulSoup

def extract_body(payload):
    if "parts" not in payload:
        data = payload["body"].get("data")
        if not data:
            return ""
        return base64.urlsafe_b64decode(data).decode()

    for part in payload["parts"]:
        if part["mimeType"] == "text/html":
            html = base64.urlsafe_b64decode(
                part["body"]["data"]
            ).decode()
            return BeautifulSoup(html, "html.parser").get_text()

        if part["mimeType"] == "text/plain":
            return base64.urlsafe_b64decode(
                part["body"]["data"]
            ).decode()

    return ""
