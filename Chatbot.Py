print("Hello! I am your chatbot.")
print("Type 'bye' to end the chat.")

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Chatbot: Goodbye!")
        break
    else:
        print("Chatbot: You said '" + user + "'")
