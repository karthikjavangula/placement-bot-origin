from google import genai
from app.config.settings import GEMINI_API_KEY
from app.llm.prompts import PROMPT_TEMPLATE

client = genai.Client(api_key=GEMINI_API_KEY)

def clean_json(text) -> str:
    # Remove json``` in the start and ``` in the end if they exist
    text = text.strip()
    if text.startswith("```json"):
        text = text.split("```json")[1]
    elif text.startswith("json"):
        text = text.split("json")[1]
    elif text.startswith("```"):
        text = text.split("```")[1]
    # Remove trailing ``` if present
    if text.endswith("```"):
        text = text.rsplit("```", 1)[0]
    return text.strip()

def analyze_email(profile_text, email_text, attachments):
    prompt = PROMPT_TEMPLATE.format(
        profile=profile_text,
        email=email_text,
        attachments=attachments
    )

    print("Prompt to LLM:", prompt) # debug only

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )

    raw_text = response.text
    return clean_json(raw_text)
