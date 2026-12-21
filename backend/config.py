
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    APP_NAME: str = "GenAI Assistant"
    APP_VERSION: str = "1.0.0"

    MODEL_NAME: str = "gemini-3.5-flash-lite"

settings = Settings()

if not settings.GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please configure it in your .env file."
    )
