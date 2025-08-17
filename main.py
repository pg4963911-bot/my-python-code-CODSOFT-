import datetime

print("Simple ChatBot - type 'bye' to end the chat")
print("Type 'help' to know what I can do\n")

while True:
    msg = input("You: ").lower().strip()

    if msg in ["hi", "hello", "hey"]:
        print("Bot: Hello! How are you?")

    elif "how are you" in msg:
        print("Bot: I'm doing good, how about you?")

    elif "your name" in msg:
        print("Bot: My name is ChatBot, what's yours?")

    elif msg == "time":
        now = datetime.datetime.now()
        print("Bot: The current time is:", now.strftime("%H:%M:%S"))

    elif msg == "date":
        today = datetime.date.today()
        print("Bot: Today's date is:", today.strftime("%d-%m-%Y"))

    elif "thanks" in msg:   
        print("Bot: Welcome! Glad I could help.")

    elif "help" in msg:
        print("Bot: You can ask me things like 'hi', 'how are you', 'time', 'date', 'your name'.")

    elif "bye" in msg:
        print("Bot: Goodbye! See you later ")
        break

    else:
        print("Bot: Sorry, I didn't understand that. Can you rephrase?")
