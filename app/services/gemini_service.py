import re
import google.generativeai as genai

from app.config import settings
from app.logger import logger
from app.prompts import summarize_prompt, translate_prompt, generate_email_prompt
from app.utils.parsers import parse_email_response

# ---------------------------
# Gemini setup (best effort)
# ---------------------------
GEMINI_ENABLED = True

try:
    if not settings.GEMINI_API_KEY:
        GEMINI_ENABLED = False
        logger.warning("GEMINI_API_KEY missing. Gemini mode disabled.")
    else:
        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel(settings.GEMINI_MODEL)
except Exception as e:
    GEMINI_ENABLED = False
    logger.exception(f"Failed to initialize Gemini: {e}")


# ---------------------------
# Fallback helpers
# ---------------------------
def fallback_summarize_text(text: str, max_words: int) -> str:
    """
    Very simple extractive fallback:
    - Split into sentences
    - Take first few sentences until max_words is reached
    """
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    summary_parts = []
    word_count = 0

    for sentence in sentences:
        sentence_words = sentence.split()
        if word_count + len(sentence_words) <= max_words:
            summary_parts.append(sentence)
            word_count += len(sentence_words)
        else:
            remaining = max_words - word_count
            if remaining > 0:
                summary_parts.append(" ".join(sentence_words[:remaining]))
            break

    summary = " ".join(summary_parts).strip()
    return summary if summary else text[:300]


def fallback_translate_text(text: str, target_language: str) -> str:
    """
    Minimal fallback translator.
    For demo purposes, supports a few English -> Hindi phrases.
    Otherwise returns a clear fallback message.
    """
    target = target_language.lower().strip()

    english_to_hindi = {
        "hello": "नमस्ते",
        "how are you": "आप कैसे हैं",
        "i hope you are doing well": "मुझे आशा है कि आप अच्छे होंगे",
        "thank you": "धन्यवाद",
        "good morning": "सुप्रभात",
        "good evening": "शुभ संध्या",
    }

    if target == "hindi":
        lowered = text.lower().strip()
        # direct exact match first
        if lowered in english_to_hindi:
            return english_to_hindi[lowered]

        # phrase-based rough replacement
        result = text
        for eng, hin in english_to_hindi.items():
            result = re.sub(eng, hin, result, flags=re.IGNORECASE)

        if result != text:
            return result

        return f"[Fallback translation] {text} (Target language: Hindi)"

    return f"[Fallback translation] {text} (Target language: {target_language})"


def fallback_generate_email(purpose: str, recipient_name: str, sender_name: str, tone: str) -> dict:
    subject = purpose.strip().capitalize()

    if tone == "professional" or tone == "formal" or tone == "polite":
        body = f"""Dear {recipient_name},

I hope you are doing well.

I am writing this email regarding {purpose}. Kindly consider my request.

Please let me know if any additional information is required from my side.

Regards,
{sender_name}"""
    elif tone == "friendly":
        body = f"""Hi {recipient_name},

Hope you're doing well.

I wanted to reach out regarding {purpose}. Please let me know if we can proceed with it.

Thanks,
{sender_name}"""
    else:
        body = f"""Hello {recipient_name},

I am writing regarding {purpose}.

Thanks,
{sender_name}"""

    return {
        "subject": subject,
        "email_body": body
    }


# ---------------------------
# Main service functions
# ---------------------------
def summarize_text(text: str, max_words: int) -> str:
    if GEMINI_ENABLED:
        try:
            prompt = summarize_prompt(text, max_words)
            logger.info("Calling Gemini API for summarization")
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            logger.warning(f"Gemini summarization failed. Using fallback. Error: {e}")

    return fallback_summarize_text(text, max_words)


def translate_text(text: str, target_language: str) -> str:
    if GEMINI_ENABLED:
        try:
            prompt = translate_prompt(text, target_language)
            logger.info("Calling Gemini API for translation")
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            logger.warning(f"Gemini translation failed. Using fallback. Error: {e}")

    return fallback_translate_text(text, target_language)


def generate_email(purpose: str, recipient_name: str, sender_name: str, tone: str) -> dict:
    if GEMINI_ENABLED:
        try:
            prompt = generate_email_prompt(purpose, recipient_name, sender_name, tone)
            logger.info("Calling Gemini API for email generation")
            response = model.generate_content(prompt)
            return parse_email_response(response.text.strip())
        except Exception as e:
            logger.warning(f"Gemini email generation failed. Using fallback. Error: {e}")

    return fallback_generate_email(purpose, recipient_name, sender_name, tone)