PROMPT_TEMPLATE = """
You assist a student with college placement emails.

IMPORTANT:
- If this is any hiring or placement-related email, mark is_hiring_email = true.
- If eligibility is unclear or partially matching, classify as POSSIBLY YES.
- False positives are acceptable. False negatives are not.

User Profile (ground truth):
{profile}

Email Content:
{email}

Attachments:
{attachments}

Respond ONLY in valid JSON with:
- is_hiring_email (true/false)
- company_name
- sender_context
- summary (include talks, visits, venue, next steps)
- deadline
- eligibility_criteria (list)
- eligibility_verdict (YES / POSSIBLY YES / NO)
- eligibility_reason
- role_description
- company_background
"""
