import datetime

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if "hello" in user or "hi" in user:
        print("Chatbot: Hi there!")

    elif "how are you" in user:
        print("Chatbot: I'm doing great! How about you?")

    elif "your name" in user or "who are you" in user:
        print("Chatbot: I'm your AI chatbot.")

    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Chatbot: Current time is", current_time)

    elif "add" in user:
        print("Chatbot: Enter two numbers")
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Chatbot: Result =", a + b)

    elif "my name is" in user:
        name = user.replace("my name is", "").strip()
        print(f"Chatbot: Nice to meet you {name}!")

    elif "bye" in user or "exit" in user:
        print("Chatbot: Goodbye!")
        break

    else:
        print("Chatbot: Sorry, I don't understand.")