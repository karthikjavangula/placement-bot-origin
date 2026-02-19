import base64
from bs4 import BeautifulSoup


def decode_base64(data):
    return base64.urlsafe_b64decode(data).decode(errors="ignore")


def extract_body(payload):
    """
    Recursively walk MIME parts to find text/plain first,
    fallback to text/html if plain not found.
    """

    def walk(parts):
        plain_text = None
        html_text = None

        for part in parts:
            mime_type = part.get("mimeType", "")
            body = part.get("body", {})

            # If nested parts, recurse
            if "parts" in part:
                nested_plain, nested_html = walk(part["parts"])
                plain_text = plain_text or nested_plain
                html_text = html_text or nested_html

            elif mime_type == "text/plain" and "data" in body:
                plain_text = decode_base64(body["data"])

            elif mime_type == "text/html" and "data" in body:
                html = decode_base64(body["data"])
                html_text = BeautifulSoup(html, "html.parser").get_text()

        return plain_text, html_text

    if "parts" not in payload:
        data = payload.get("body", {}).get("data")
        if data:
            return decode_base64(data)
        return ""

    plain, html = walk(payload["parts"])

    # Prefer plain text
    if plain:
        return plain

    if html:
        return html

    return ""