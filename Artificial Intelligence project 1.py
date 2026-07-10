# ==========================================
# Rule-Based Chatbot
# ==========================================

print("=" * 50)
print("🤖 Welcome to the Rule-Based Chatbot!")
print("Type 'help' to see available commands.")
print("Type 'exit' or 'bye' to end the chat.")
print("=" * 50)

while True:
    user = input("\nYou: ").strip().lower()

    # Greetings
    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you today?")

    # Asking name
    elif user == "your name":
        print("Bot: My name is RuleBot. Nice to meet you!")

    # Asking about chatbot
    elif user == "who are you":
        print("Bot: I am a simple rule-based chatbot built using Python.")

    # Asking how are you
    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    # Asking time
    elif user == "time":
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"Bot: The current time is {current_time}")

    # Asking date
    elif user == "date":
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"Bot: Today's date is {current_date}")

    # Asking about Python
    elif user == "python":
        print("Bot: Python is a popular programming language used for AI, Data Science, Web Development, and more.")

    # Asking about Data Science
    elif user == "data science":
        print("Bot: Data Science involves collecting, analyzing, and visualizing data to gain insights.")

    # Help command
    elif user == "help":
        print("\nAvailable Commands:")
        print("- hi / hello / hey")
        print("- your name")
        print("- who are you")
        print("- how are you")
        print("- time")
        print("- date")
        print("- python")
        print("- data science")
        print("- help")
        print("- bye / exit")

    # Exit
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a wonderful day. 😊")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.")
