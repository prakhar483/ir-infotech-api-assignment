from pydantic import BaseModel, Field, field_validator


class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=10, description="Text to summarize")
    max_words: int = Field(80, ge=20, le=300, description="Maximum words in summary")


class SummarizeResponse(BaseModel):
    summary: str


class TranslateRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Text to translate")
    target_language: str = Field(..., min_length=2, max_length=50)


class TranslateResponse(BaseModel):
    translated_text: str


class GenerateEmailRequest(BaseModel):
    purpose: str = Field(..., min_length=5, description="Why the email is being written")
    recipient_name: str = Field(..., min_length=2, max_length=100)
    sender_name: str = Field(..., min_length=2, max_length=100)
    tone: str = Field("professional", description="Tone of the email")

    @field_validator("tone")
    @classmethod
    def validate_tone(cls, value: str):
        allowed = {"professional", "formal", "friendly", "polite", "casual"}
        value = value.lower().strip()
        if value not in allowed:
            raise ValueError(f"Tone must be one of: {', '.join(allowed)}")
        return value


class GenerateEmailResponse(BaseModel):
    subject: str
    email_body: str