def chatbot():
    print("===================================")
    print("        🤖 BASIC CHATBOT")
    print("===================================")
    print("Hello! I am a simple chatbot.")
    print("You can talk to me using simple messages.")
    print("Type 'bye' anytime to exit.")
    print("-----------------------------------")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Bot: Hi! Nice to meet you!")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks! How are you?")

        elif user_input == "i am fine" or user_input == "i'm fine":
            print("Bot: That's great to hear! 😊")

        elif user_input == "what is your name":
            print("Bot: My name is Python Bot.")

        elif user_input == "who are you":
            print("Bot: I am a simple rule-based chatbot.")

        elif user_input == "what can you do":
            print("Bot: I can respond to simple messages and have a basic conversation.")

        elif user_input == "help":
            print("Bot: You can say hello, ask how I am, ask my name, or say bye.")

        elif user_input == "thank you" or user_input == "thanks":
            print("Bot: You're welcome! 😊")

        elif user_input == "good morning":
            print("Bot: Good morning! Have a wonderful day!")

        elif user_input == "good night":
            print("Bot: Good night! Sleep well! 🌙")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day! 👋")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

    print("===================================")
    print("       Chatbot session ended.")
    print("===================================")


chatbot()