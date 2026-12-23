
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel


# Define the expected response structure
class UserProfile(BaseModel):
    name: str
    city: str
    profession: str


def main():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("Error: API key not found.")
        return

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=30000)
    )

    # Get details from the user
    user_text = input("Enter user details: ").strip()

    if not user_text:
        print("Please enter some details.")
        return

    print("\nGenerating structured response...")

    try:
        response = client.models.generate_content(
            model="gemini-4-hydrogen",
            contents=f"""
            Extract the person's details from the following text:

            {user_text}
            """,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=UserProfile
            )
        )

        user = response.parsed

        if user is None:
            print("No structured response received.")
            return

        print("\nStructured Response:")
        print(user)

        print("\nDictionary Format:")
        print(user.model_dump())

    except Exception as error:
        print("\nAPI Error:", error)


if __name__ == "__main__":
    main()
