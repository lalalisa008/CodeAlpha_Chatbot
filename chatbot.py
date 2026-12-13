def get_bot_reply(user_message):
    message = user_message.strip().lower()

    if message in ("hello", "hi", "hey"):
        return "Hi!"
    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks!"
    elif message in ("what is your name", "what is your name?", "who are you"):
        return "I'm a simple Python chatbot."
    elif message in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "I'm not sure how to reply to that yet. Try saying 'hello', 'how are you', or 'bye'."


def run_chatbot():
    print("=== Simple Chatbot ===")
    print("Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ")
        reply = get_bot_reply(user_input)
        print(f"Bot: {reply}")

        if user_input.strip().lower() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    run_chatbot()
