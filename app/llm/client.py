from google import genai
from app.config.settings import GEMINI_API_KEY
from app.llm.prompts import PROMPT_TEMPLATE

client = genai.Client(api_key=GEMINI_API_KEY)

def clean_json(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
    return text.strip()

def analyze_email(profile_text, email_text, attachments):
    prompt = PROMPT_TEMPLATE.format(
        profile=profile_text,
        email=email_text,
        attachments=attachments
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text
    return clean_json(raw_text)
