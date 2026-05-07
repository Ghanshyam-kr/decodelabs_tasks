print("Simple Chatbot Started!")
print("You can say:")
print("- hello")
print("- how are you")
print("- bye")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi there!")

    elif user == "how are you":
        print("Bot: I am doing great!")

    elif user == "what is your name":
        print("Bot: I am a simple chatbot.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")