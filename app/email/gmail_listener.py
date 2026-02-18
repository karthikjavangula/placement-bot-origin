import base64
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    return build("gmail", "v1", credentials=creds)

def fetch_unread_emails(service):
    results = service.users().messages().list(
        userId="me",
        q="is:unread newer_than:2h"
    ).execute()

    return results.get("messages", [])

def get_message(service, msg_id):
    return service.users().messages().get(
        userId="me",
        id=msg_id,
        format="full"
    ).execute()
