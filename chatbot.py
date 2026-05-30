"""
Basic Rule-Based Chatbot
========================

Project goal:
Build a simple text-based chatbot that responds to user messages using
predefined rules.

How the chatbot works:
1. The program welcomes the user.
2. It repeatedly asks the user to type a message.
3. The message is cleaned by removing extra spaces and converting it to
   lowercase. This makes the chatbot case-insensitive.
4. The chatbot uses if-elif conditions to choose a response.
5. The conversation continues until the user types "bye".
6. Non-empty messages and bot responses are saved in chat_history.txt.

How to run the program:
1. Make sure Python is installed on your computer.
2. Open a terminal or command prompt.
3. Go to the folder that contains this file.
4. Run this command:

   python chatbot.py

Example terminal conversation:
PyBot: Welcome! I am PyBot, your simple rule-based chatbot.
PyBot: Type 'help' to see what I can respond to.
You: hello
PyBot: Hi!
You: how are you
PyBot: I'm fine, thanks!
You: tell me a joke
PyBot: Why did the programmer quit their job? Because they did not get arrays.
You: bye
PyBot: Goodbye!

Future improvement ideas:
- Add more questions and answers.
- Use a dictionary to store responses.
- Give the chatbot a simple memory of the user's name.
- Build a graphical interface.
- Use natural language processing for smarter conversations.
"""

from datetime import datetime


CHAT_HISTORY_FILE = "chat_history.txt"


def show_welcome_message():
    """Display the first message the user sees when the chatbot starts."""
    print("PyBot: Welcome! I am PyBot, your simple rule-based chatbot.")
    print("PyBot: Type 'help' to see what I can respond to.")


def get_user_input():
    """Ask the user for a message and return it without extra spaces."""
    user_message = input("You: ")
    return user_message.strip()


def normalize_message(message):
    """Convert a message to lowercase so matching is case-insensitive."""
    return message.lower()


def get_response(message):
    """
    Return a chatbot response using simple rules.

    This function uses if-elif conditions, which are great for beginners
    learning how programs make decisions.
    """
    normalized_message = normalize_message(message)

    # Exact matches for common beginner chatbot messages.
    if normalized_message == "hello":
        return "Hi!"
    elif normalized_message == "hi":
        return "Hi!"
    elif normalized_message == "how are you":
        return "I'm fine, thanks!"
    elif normalized_message == "what is your name":
        return "My name is PyBot."
    elif normalized_message == "help":
        return (
            "You can say: hello, hi, how are you, what is your name, "
            "joke, weather, time, or bye."
        )
    elif normalized_message == "bye":
        return "Goodbye!"

    # Simple keyword matching for bonus conversation topics.
    elif "joke" in normalized_message:
        return "Why did the programmer quit their job? Because they did not get arrays."
    elif "weather" in normalized_message:
        return "I cannot check live weather yet, but I hope it is nice outside!"
    elif "time" in normalized_message:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    # Default response for messages the chatbot does not understand.
    else:
        return "Sorry, I don't understand that."


def save_chat_history(user_message, bot_response):
    """
    Save one user message and one bot response to a text file.

    If the file cannot be written, the chatbot prints a warning and keeps
    running instead of crashing.
    """
    try:
        with open(CHAT_HISTORY_FILE, "a", encoding="utf-8") as history_file:
            history_file.write(f"You: {user_message}\n")
            history_file.write(f"PyBot: {bot_response}\n")
            history_file.write("-" * 30 + "\n")
    except OSError:
        print("PyBot: Warning - I could not save this message to chat history.")


def run_chatbot():
    """Run the chatbot until the user types 'bye'."""
    show_welcome_message()

    while True:
        user_message = get_user_input()

        # Empty input handling keeps the chatbot from responding to nothing.
        if user_message == "":
            print("PyBot: Please type something so I can respond.")
            continue

        bot_response = get_response(user_message)
        print(f"PyBot: {bot_response}")
        save_chat_history(user_message, bot_response)

        # End the chat after saying goodbye.
        if normalize_message(user_message) == "bye":
            break


if __name__ == "__main__":
    run_chatbot()
