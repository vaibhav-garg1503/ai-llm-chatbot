
import os
from dotenv import load_dotenv
from google import genai

def main():
    # Load API key from .env
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file")

    # Create Gemini client
    from google.genai import types

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=30000)
    )
    print("Connecting to Gemini...")

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Explain what AI is in simple words."
    )

    print("Response received!")

    # Display response
    print("\nGemini Response:")
    print(response.text)

if __name__ == "__main__":
    main()