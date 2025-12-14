import os
import google.generativeai as genai
from config import Config
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
    exit(1)

genai.configure(api_key=api_key)

print(f"Testing generation with model: {Config.LLM_MODEL}")

try:
    model = genai.GenerativeModel(Config.LLM_MODEL)
    response = model.generate_content("Hello! Are you working?")
    print("\n--- Response from Gemini ---")
    print(response.text)
    print("\nSUCCESS: API Key is valid and working.")
except Exception as e:
    print(f"\nERROR: {e}")
