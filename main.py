def get_response(user_message):
    response = ""

    if "hello" in user_message or "hi" in user_message:
        response += "Hello! How can I help you?\n"

    if "how are you" in user_message:
        response += "I'm doing great!\n"

    if "bye" in user_message:
        response += "Goodbye!\n"

    if response == "":
        response = "Sorry, I don't understand that."

    return response


def main():
    print("Welcome to AI Chatbot!")
    print("Type 'exit' to stop the chatbot.\n")

    while True:
        user_message = input("You: ").lower().strip()

        if user_message == "exit":
            print("Bot: Goodbye!")
            break

        response = get_response(user_message)
        print("Bot:", response)


if __name__ == "__main__":
    main()