
import os
from dotenv import load_dotenv
from google import genai


def get_response(client, user_message):
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_message
        )

        return response.text or "I couldn't generate a response."

    except Exception as error:
        print(f"\nAPI Error: {error}")
        return "Sorry, something went wrong. Please try again."


def main():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env file.")
        return

    client = genai.Client(api_key=api_key)

    print("Welcome to Gemini AI Chatbot!")
    print("Type 'exit' to stop the chatbot.\n")

    while True:
        user_message = input("You: ").strip()

        if user_message.lower() == "exit":
            print("Bot: Goodbye!")
            break

        if not user_message:
            continue

        response = get_response(client, user_message)
        print("\nBot:", response, "\n")


if __name__ == "__main__":
    main()
