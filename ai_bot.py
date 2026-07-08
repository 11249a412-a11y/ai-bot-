import random

print("=" * 50)
print("      Welcome to AI ChatBot")
print("Type 'exit' to end the chat.")
print("=" * 50)

responses = {
    "hello": ["Hi!", "Hello!", "Hey there!"],
    "hi": ["Hello!", "Hi!", "Nice to meet you!"],
    "how are you": ["I'm doing great!", "I'm fine. Thanks for asking!", "I'm always ready to help!"],
    "your name": ["I'm Python AI Bot.", "You can call me AI Bot."],
    "who created you": ["I was created using Python.", "A Python programmer created me."],
    "what can you do": [
        "I can answer simple questions.",
        "I can chat with you.",
        "I can help you learn Python."
    ],
    "python": [
        "Python is an easy programming language.",
        "Python is popular for AI, web development, and automation."
    ],
    "bye": ["Goodbye!", "See you later!", "Have a great day!"]
}

while True:
    user = input("\nYou: ").lower()

    if user == "exit":
        print("Bot: Goodbye! 👋")
        break

    found = False

    for key in responses:
        if key in user:
            print("Bot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("Bot: Sorry, I don't understand that. Can you ask something else?")