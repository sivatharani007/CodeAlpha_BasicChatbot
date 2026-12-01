def chatbot_response(user_input):
    user_input = user_input.lower()
    if user_input == "hello":
        return "Hi! How can I help you?"
    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"
    elif user_input == "what is your name":
        return "I'm Python Chatbot!"
    elif user_input == "who created you":
        return "I was created using Python."
    elif user_input == "help":
        return "You can say hello, ask how are you, or say bye."
    elif user_input == "bye":
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I don't understand that."
print("===== WELCOME TO PYTHON CHATBOT =====")
print("Type 'bye' to exit the chatbot.")
while True:
    user = input("\nYou: ")
    response = chatbot_response(user)
    print("Bot:", response)
    if user.lower() == "bye":
        break
print("\nChatbot session ended.")
