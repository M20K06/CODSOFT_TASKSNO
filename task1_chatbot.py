"""
TASK 1: Rule-Based Chatbot
CodSoft AI Internship

Ye chatbot if-else statements aur keyword matching use karke
user ke sawalon ka jawab deta hai.
"""

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hello! How are you doing today?"

    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! How about you?"

    elif "your name" in user_input:
        return "I am a simple rule-based chatbot built for the CodSoft AI Internship."

    elif "help" in user_input:
        return "I can chat about basic things like greetings, time, and weather. Try asking me something!"

    elif "time" in user_input:
        import datetime
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"

    elif "weather" in user_input:
        return "I can't check live weather right now, but I hope it's sunny where you are!"

    elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
        return "Goodbye! Have a great day!"

    elif "thank" in user_input:
        return "You're welcome!"

    else:
        return "Sorry, I didn't understand that. Can you rephrase?"


def main():
    print("Chatbot: Hi! I'm a rule-based chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Chatbot:", response)
        if "bye" in user_input.lower() or "exit" in user_input.lower() or "quit" in user_input.lower():
            break


if __name__ == "__main__":
    main()
