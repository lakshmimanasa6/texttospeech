import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")
FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def validate_config():
    missing = []

    if not SERP_API_KEY:
        missing.append("SERP_API_KEY")
    if not FIRECRAWL_API_KEY:
        missing.append("FIRECRAWL_API_KEY")
    if not DEEPGRAM_API_KEY:
        missing.append("DEEPGRAM_API_KEY")
    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")

    if missing:
        raise EnvironmentError(
            f"Missing environment variables: {', '.join(missing)}"
        )


# Validate immediately
validate_config()
