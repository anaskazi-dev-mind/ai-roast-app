import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load your key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: No API Key found in .env file!")
else:
    print(f"Key found: {api_key[:5]}...") # Prints first 5 chars to verify

    try:
        genai.configure(api_key=api_key)
        print("\n--- AVAILABLE MODELS ---")
        for m in genai.list_models():
            # Only show models that can generate content
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)
        print("------------------------")
    except Exception as e:
        print(f"Connection Error: {e}")