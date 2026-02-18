import json
import time
from app.email.gmail_listener import (
    get_gmail_service,
    fetch_unread_emails,
    get_message
)
from app.email.parser import extract_body
from app.email.attachments import extract_attachments
from app.llm.client import analyze_email
from app.alerts.telegram import send_message, send_file

CHECK_INTERVAL_SECONDS = 60


def process_emails(service, profile_text):
    messages = fetch_unread_emails(service)

    if not messages:
        print("No new emails.")
        return

    for m in messages:
        msg = get_message(service, m["id"])
        body = extract_body(msg["payload"])
        attachments = extract_attachments(service, msg)

        llm_response = analyze_email(profile_text, body, attachments)
        print("LLM Response:", llm_response)

        try:
            data = json.loads(llm_response)
        except Exception as e:
            print("JSON parsing failed:", e)
            continue

        if not data.get("is_hiring_email"):
            print("Not a hiring email. Skipping.")
            continue

        message = f"""
📢 Placement Opportunity

🏢 Company: {data.get('company_name')}
📨 From: {data.get('sender_context')}
⏰ Deadline: {data.get('deadline')}

📝 Summary:
{data.get('summary')}

🎓 Eligibility:
{chr(10).join(data.get('eligibility_criteria', []))}

✅ Eligibility Verdict:
{data.get('eligibility_verdict')} – {data.get('eligibility_reason')}

💼 Role:
{data.get('role_description')}

🧠 Company:
{data.get('company_background')}
"""

        send_message(message.strip())

        for att in attachments:
            send_file(att["path"])

        print("Alert sent.")


def main():
    service = get_gmail_service()

    with open("app/config/my_profile.json") as f:
        profile_text = f.read()

    print("Placement Bot running... Press Ctrl+C to stop.")

    try:
        while True:
            process_emails(service, profile_text)
            time.sleep(CHECK_INTERVAL_SECONDS)

    except KeyboardInterrupt:
        print("Bot stopped.")


if __name__ == "__main__":
    main()
