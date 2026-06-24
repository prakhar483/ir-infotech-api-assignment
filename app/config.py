import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "IR INFOTECH Python & API Development Assignment"
    APP_VERSION = "1.0.0"

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")


settings = Settings()