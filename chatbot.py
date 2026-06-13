# Decode Labs - Project 1: Rule-Based Chatbot

import random

# --------------------------------------------------
# KNOWLEDGE BASE
# --------------------------------------------------

knowledge_base = {
    "greeting": {
        "triggers": ["hello", "hi", "hey", "howdy", "good morning", "good evening"],
        "responses": [
            "Hello! How can I help you?",
            "Hey there! What can I do for you?",
            "Hi! Nice to meet you.",
        ],
    },
    "farewell": {
        "triggers": ["bye", "goodbye", "see you", "take care", "farewell"],
        "responses": [
            "Goodbye! Have a great day!",
            "See you later!",
            "Take care!",
        ],
    },
    "thanks": {
        "triggers": ["thanks", "thank you", "thx", "ty"],
        "responses": [
            "You're welcome!",
            "Happy to help!",
            "No problem at all!",
        ],
    },
    "about": {
        "triggers": ["who are you", "what are you", "your name", "introduce yourself"],
        "responses": [
            "I'm DecodeBot, a simple rule-based chatbot built for Decode Labs Project 1.",
            "My name is DecodeBot! I was created as part of Decode Labs.",
        ],
    },
    "help": {
        "triggers": ["help", "what can you do", "commands", "options"],
        "responses": [
            "I can:\n  - Greet you\n  - Tell you about myself\n  - Tell a joke\n  - Answer how I'm doing\n  Type 'quit' to exit.",
        ],
    },
    "joke": {
        "triggers": ["joke", "tell me a joke", "funny", "make me laugh"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the chatbot go to school? To improve its language model!",
            "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
        ],
    },
    "feeling": {
        "triggers": ["how are you", "are you okay", "how do you feel", "how's it going"],
        "responses": [
            "I'm just a bot, but I'm doing great! How about you?",
            "Running smoothly! What can I do for you?",
        ],
    },
}

exit_words = ["quit", "exit", "bye", "goodbye"]

# --------------------------------------------------
# MAIN FUNCTION
# --------------------------------------------------

def get_response(user_input):
    
    user_input = user_input.lower().strip()

    if user_input in exit_words:
        return "exit"

    for intent in knowledge_base:
        triggers = knowledge_base[intent]["triggers"]
        for trigger in triggers:
            if trigger in user_input:
                responses = knowledge_base[intent]["responses"]
                return random.choice(responses)

    
    return "Sorry, I didn't understand that. Type 'help' to see what I can do."

# --------------------------------------------------
# INPUT LOOP
# --------------------------------------------------

print("DecodeBot: Hello! I'm DecodeBot. Type 'help' for options or 'quit' to exit.")
print("-" * 50)

while True:
    user_input = input("You: ")

    if user_input.strip() == "":
        continue

    response = get_response(user_input)

    if response == "exit":
        print("DecodeBot: Goodbye! Thanks for chatting.")
        break

    print("DecodeBot:", response)
