
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("Error: GEMINI_API_KEY not found.")
        return

    # Set a 30-second request timeout
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=30000)
    )

    chat = client.chats.create(
        model="gemini-4-hydrogen"
    )

    print("Welcome to Gemini AI Chatbot!")
    print("Type 'exit' to stop the chatbot.\n")

    while True:
        user_message = input("You: ").strip()

        if user_message.lower() == "exit":
            print("Bot: Goodbye!")
            break

        if not user_message:
            continue

        try:
            print("\nBot is thinking...")

            response = chat.send_message(user_message)

            print("\nBot:", response.text, "\n")

        except Exception as error:
            error_message = str(error)

            if "429" in error_message:
                print("\nRate limit reached.")
                print("Please wait before sending another message.")

            elif "503" in error_message:
                print("\nGemini server is busy.")
                print("Please try again after some time.")

            elif "504" in error_message:
                print("\nRequest timed out.")
                print("Please try again.")

            else:
                print("\nUnexpected API Error:", error)

            print()


if __name__ == "__main__":
    main()
