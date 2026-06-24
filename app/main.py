from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from app.config import settings
from app.logger import logger
from app.schemas import (
    SummarizeRequest,
    SummarizeResponse,
    TranslateRequest,
    TranslateResponse,
    GenerateEmailRequest,
    GenerateEmailResponse
)
from app.services.gemini_service import summarize_text, translate_text, generate_email

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="REST API built for IR INFOTECH assignment using FastAPI and Gemini API."
)


@app.get("/")
def root():
    return {
        "message": "IR INFOTECH Python & API Assignment is running successfully.",
        "docs_url": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "API is healthy and running."
    }


@app.post("/summarize", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    try:
        logger.info("Received request at /summarize")
        summary = summarize_text(request.text, request.max_words)
        return SummarizeResponse(summary=summary)
    except Exception as e:
        logger.exception("Error occurred in /summarize")
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")


@app.post("/translate", response_model=TranslateResponse)
def translate(request: TranslateRequest):
    try:
        logger.info("Received request at /translate")
        translated_text = translate_text(request.text, request.target_language)
        return TranslateResponse(translated_text=translated_text)
    except Exception as e:
        logger.exception("Error occurred in /translate")
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")


@app.post("/generate-email", response_model=GenerateEmailResponse)
def generate_email_api(request: GenerateEmailRequest):
    try:
        logger.info("Received request at /generate-email")
        result = generate_email(
            purpose=request.purpose,
            recipient_name=request.recipient_name,
            sender_name=request.sender_name,
            tone=request.tone
        )
        return GenerateEmailResponse(**result)
    except Exception as e:
        logger.exception("Error occurred in /generate-email")
        raise HTTPException(status_code=500, detail=f"Email generation failed: {str(e)}")


@app.exception_handler(Exception)
def global_exception_handler(request, exc):
    logger.exception("Unhandled exception occurred")
    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected error occurred. Please try again later."}
    )