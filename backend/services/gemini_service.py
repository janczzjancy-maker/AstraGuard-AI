
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load Main Project .env
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client(api_key=api_key) if api_key else None


def analyze_with_gemini(description):

    if client is None:
        return "Gemini API key is missing. Check your .env file."

    prompt = f"""
    You are AstraGuard AI, a cybersecurity threat analyst.

    Analyze this security incident.

    Provide:
    1. Threat type
    2. Severity
    3. Threat explanation
    4. Security recommendations
    5. Defensive response actions

    Incident: {description}

    Only provide defensive cybersecurity guidance.
    """

    # Automatic Retry System
    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )

            return response.text or "No response received from Gemini."

        except Exception as error:

            error_message = str(error)

            if "503" in error_message or "429" in error_message:

                if attempt < 2:
                    wait_time = 2 ** (attempt + 1)
                    print(f"Gemini busy. Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
                else:
                    return "Gemini is currently busy. Please try again later."

            else:
                return f"Gemini analysis failed: {error}"

    return "Gemini analysis failed after retries."
