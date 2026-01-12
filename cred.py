import os

from dotenv import load_dotenv

# Loading environment variable
load_dotenv()

# Getting gemini api key
gemini_api_key = os.getenv("GOOGLE_API_KEY", "")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
MEM0_API_KEY = os.getenv("MEM0_API_KEY")


if not gemini_api_key:
    raise EnvironmentError("Gemini API Key is not found.")

if not MEM0_API_KEY:
    raise ValueError("MEM0_API_KEY not found in environment")