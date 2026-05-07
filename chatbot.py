
print("AI Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! How are you?")

    elif user == "how are you":
        print("Bot: I am fine!")

    elif user == "your name":
        print("Bot: I am an AI Chatbot.")

    elif user == "ai":
        print("Bot: AI means Artificial Intelligence.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
