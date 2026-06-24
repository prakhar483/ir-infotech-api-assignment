# IR INFOTECH - Python & API Development Assignment

## Overview
This project is a REST API built using **FastAPI** for the IR INFOTECH Python & API Development assignment.

The API provides three AI-related endpoints:
- **Text Summarization**
- **Text Translation**
- **Email Generation**

The application is designed with:
- **FastAPI** for API development
- **Pydantic** for request validation
- **Logging** for monitoring requests and errors
- **Gemini API integration** for AI-powered responses
- **Fallback logic** to ensure graceful handling if external AI API quota/rate-limit issues occur

---

## Features
- `POST /summarize` → Summarizes input text
- `POST /translate` → Translates input text into a target language
- `POST /generate-email` → Generates an email based on purpose, recipient, sender, and tone
- Input validation using Pydantic models
- Structured project organization
- Logging to both console and log file
- Error handling with meaningful API responses
- Fallback support if Gemini API is unavailable due to quota or runtime issues

---

## Project Structure

```bash
ir_infotech_api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── logger.py
│   ├── prompts.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── gemini_service.py
│   └── utils/
│       ├── __init__.py
│       └── parsers.py
│
├── logs/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
Tech Stack
Python
FastAPI
Uvicorn
Pydantic
python-dotenv
Google Gemini API

Setup Instructions
1. Clone or download the project

Place the project folder on your local system.

2. Create and activate a virtual environment

Windows
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Configure environment variables

Create a .env file in the project root and add:
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=models/gemini-2.0-flash
Note: Gemini API integration is implemented in the project.
If Gemini quota/rate-limit/API access issues occur, the application falls back to local logic so that the API remains functional.

5. Run the application
uvicorn app.main:app --reload

# API Endpoints
1. Health Check
GET /health

Response 
{
  "status": "success",
  "message": "API is healthy and running."
}

2. Summarize Text
POST /summarize
Request Body
{
  "text": "Artificial intelligence is transforming industries by automating repetitive tasks, improving decision-making, and enabling new capabilities in healthcare, finance, education, and many other sectors.",
  "max_words": 40
}

3. Translate Text
POST /translate
Request Body

{
  "text": "Hello, I hope you are doing well.",
  "target_language": "Hindi"
}

4. Generate Email
POST /generate-email
Request Body

{
  "purpose": "request leave for 2 days due to a family function",
  "recipient_name": "Mr. Sharma",
  "sender_name": "Prakhar Dwivedi",
  "tone": "professional"
}

# Validation Rules
/summarize
text must not be empty
max_words must be between 20 and 300
/translate
text must not be empty
target_language must not be empty
/generate-email
purpose must not be empty
recipient_name must not be empty
sender_name must not be empty
tone must be one of:
professional
formal
friendly
polite
casual

Logging

The application uses Python logging to log:

Incoming endpoint requests
Gemini API calls
Errors and exceptions
Fallback usage when AI API calls fail

Logs are stored in:
logs/app.log

Error Handling

The project includes:

FastAPI HTTPException handling for endpoint failures
Global exception handling for unexpected errors
Graceful fallback logic when Gemini API requests fail due to quota, rate limits, or API availability issues

Gemini Integration and Fallback Behavior

The project is designed with Gemini API as the primary AI backend for:

summarization
translation
email generation

However, during testing or execution, external API issues such as:

quota exceeded
rate limits
unsupported model access
temporary service/API failures

can interrupt AI responses.

To improve reliability, fallback logic has been added:

Summarization fallback: simple extractive summarization logic
Translation fallback: basic fallback translation handling / graceful response
Email fallback: template-based email generation

This ensures the API remains functional even if Gemini is temporarily unavailable.

API Documentation

Once the server is running, interactive Swagger documentation is available at:
http://127.0.0.1:8000/docs

How to Test
1. Start the server:

uvicorn app.main:app --reload

2.Open:
http://127.0.0.1:8000/docs

3.Test:
POST /summarize
POST /translate
POST /generate-email