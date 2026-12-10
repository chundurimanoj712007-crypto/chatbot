

def chatbot():
    print("================================")
    print("       Welcome to ChatBot!")
    print("================================")
    print("Type 'bye' to exit the chatbot.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi! How can I help you?")

        elif user_input == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks! How about you?")

        elif user_input == "what is your name":
            print("Bot: I'm a Python Rule-Based Chatbot.")

        elif user_input == "what can you do":
            print("Bot: I can chat with you and answer basic questions.")

        elif user_input == "thank you":
            print("Bot: You're welcome!")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()