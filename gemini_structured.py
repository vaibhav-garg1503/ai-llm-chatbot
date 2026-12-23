
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, EmailStr, ValidationError


# Structure expected from Gemini
class GeminiUserData(BaseModel):
    name: str | None = None
    age: int | None = None
    email: str | None = None
    city: str | None = None
    profession: str | None = None


# Final validated data
class UserProfile(BaseModel):
    name: str | None = None
    age: int | None = None
    email: EmailStr | None = None
    city: str | None = None
    profession: str | None = None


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

    user_text = input("Enter user details: ").strip()

    if not user_text:
        print("Please enter some details.")
        return

    print("\nGenerating structured response...")

    try:
        response = client.models.generate_content(
            model="gemini-4-hydrogen",
            contents=f"""
            Extract the person's details from this text:
            {user_text}

            If information is missing, return null.
            Never guess or invent information.
            """,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=GeminiUserData
            )
        )

        extracted_data = response.parsed

        if extracted_data is None:
            print("No structured response received.")
            return

        # Validate Gemini's response
        user = UserProfile.model_validate(
            extracted_data.model_dump()
        )

        print("\nValidated User Profile:")
        print(user)

        print("\nDictionary Format:")
        print(user.model_dump())

    except ValidationError as error:
        print("\nData Validation Error:")
        print(error)

    except Exception as error:
        print("\nAPI Error:", error)


if __name__ == "__main__":
    main()
