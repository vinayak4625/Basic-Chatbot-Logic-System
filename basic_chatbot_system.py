# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================
import random
import datetime

print("Basic Chatbot Logic System Started!")

# ==========================================
# 2. DEFINE CHATBOT RESPONSES
# ==========================================
responses = {
    "hello": [
        "Hello! How can I help you today?",
        "Hi there! Welcome!",
        "Hey! Nice to meet you."
    ],

    "how are you": [
        "I'm doing great! Thanks for asking.",
        "I'm fine and ready to help you.",
        "Doing well! What about you?"
    ],

    "your name": [
        "I am a Basic AI Chatbot.",
        "You can call me SmartBot.",
        "I am your virtual assistant."
    ],

    "time": [
        f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"
    ],

    "date": [
        f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}"
    ],

    "bye": [
        "Goodbye! Have a great day.",
        "See you again!",
        "Bye! Take care."
    ]
}

# ==========================================
# 3. CHATBOT RESPONSE FUNCTION
# ==========================================
def chatbot_response(user_input):

    user_input = user_input.lower()

    for key in responses.keys():

        if key in user_input:
            return random.choice(responses[key])

    return "Sorry, I do not understand that yet."

# ==========================================
# 4. START CHATBOT
# ==========================================
print("\nType 'bye' to end the conversation.\n")

while True:

    user_message = input("You: ")

    bot_reply = chatbot_response(user_message)

    print("Bot:", bot_reply)

    if "bye" in user_message.lower():
        break

# ==========================================
# 5. PROGRAM END
# ==========================================
print("\nChatbot session ended successfully!")