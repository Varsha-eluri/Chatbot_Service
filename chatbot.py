def get_response(user_input):
    user_input = user_input.lower().strip()
    if user_input in ["hello", "hi", "hey", "hii", "heyy"]:
        return "Hello! How can I help you?"
    elif user_input in ["how are you", "how r u", "how are you doing"]:
        return "I'm a bot, but I'm functioning as expected! 😊"
    elif user_input in ["bye", "exit", "goodbye"]:
        return "Goodbye! Have a great day! 👋"
    elif user_input in ["what is your name", "who are you"]:
        return "I'm a simple chatbot created by Varsha."
    else:
        return "I'm not sure how to respond to that."

print("🤖 Chatbot is ready! Type something (or 'bye' to exit)\n")

while True:
    user_input = input("You: ")
    response = get_response(user_input)
    print("Bot:", response)

    if user_input.lower().strip() in ['bye', 'exit', 'goodbye']:
        break
