import os
import base64
from app.config.settings import ATTACHMENT_DIR, ATTACHMENT_SIZE_LIMIT_MB

def extract_attachments(service, msg):
    attachments = []
    payload = msg["payload"]

    if "parts" not in payload:
        return attachments

    for part in payload["parts"]:
        if part.get("filename"):
            att_id = part["body"]["attachmentId"]
            att = service.users().messages().attachments().get(
                userId="me",
                messageId=msg["id"],
                id=att_id
            ).execute()

            data = base64.urlsafe_b64decode(att["data"])
            size_mb = len(data) / (1024 * 1024)

            path = os.path.join(ATTACHMENT_DIR, part["filename"])
            os.makedirs(ATTACHMENT_DIR, exist_ok=True)

            if size_mb <= ATTACHMENT_SIZE_LIMIT_MB:
                with open(path, "wb") as f:
                    f.write(data)

                attachments.append({
                    "filename": part["filename"],
                    "path": path,
                    "size_mb": round(size_mb, 2),
                    "mime_type": part["mimeType"]
                })

    return attachments
