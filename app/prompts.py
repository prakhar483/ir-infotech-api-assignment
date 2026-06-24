def summarize_prompt(text: str, max_words: int) -> str:
    return f"""
You are a helpful summarization assistant.

Summarize the following text in no more than {max_words} words.
Keep the summary clear, concise, and factually faithful.
Return only the summary text.

TEXT:
{text}
""".strip()


def translate_prompt(text: str, target_language: str) -> str:
    return f"""
You are a translation assistant.

Translate the following text into {target_language}.
Preserve the original meaning and tone naturally.
Return only the translated text.

TEXT:
{text}
""".strip()


def generate_email_prompt(purpose: str, recipient_name: str, sender_name: str, tone: str) -> str:
    return f"""
You are an email writing assistant.

Write a {tone} email using the following details:
- Purpose: {purpose}
- Recipient Name: {recipient_name}
- Sender Name: {sender_name}

IMPORTANT:
Return the output in EXACTLY this format:

SUBJECT: <email subject>
BODY:
<email body>

Do not add any explanation outside this format.
""".strip()