
import random
from datetime import datetime


class BasicChatbot:

    def __init__(self):
        self.user_name = None
        self.chat_history = []

        self.responses = {
            "greeting": [
                "Hello! How can I help you today?",
                "Hi there! What would you like to talk about?",
                "Hey! Nice to meet you."
            ],

            "how_are_you": [
                "I'm doing great! Thanks for asking.",
                "I'm functioning perfectly. How are you?"
            ],

            "python": [
                "Python is a popular programming language known for its simple syntax.",
                "Python is widely used in AI, Machine Learning and automation."
            ],

            "ai": [
                "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",
                "AI is used in virtual assistants, recommendation systems and computer vision."
            ],

            "machine_learning": [
                "Machine Learning is a branch of AI where systems learn patterns from data.",
                "ML algorithms use data to make predictions and decisions."
            ],

            "data_science": [
                "Data Science uses statistics, programming and machine learning to extract useful insights from data.",
                "Data Science helps analyze data and support better decision-making."
            ],

            "science": [
                "Science is the systematic study of the natural world through observation and experiments."
            ],

            "thanks": [
                "You're welcome!",
                "Happy to help!",
                "Glad I could help."
            ],

            "goodbye": [
                "Goodbye! Have a productive day!",
                "See you later! Keep learning."
            ]
        }

    def get_response(self, message):

        message = message.lower().strip()

        if not message:
            return "Please enter something so I can respond."

        if message.startswith("my name is "):
            name = message[len("my name is "):].strip()

            if name:
                self.user_name = name.title()
                return f"Nice to meet you, {self.user_name}!"

            return "Please tell me your name."

        if message in ["what is my name", "who am i"]:
            if self.user_name:
                return f"Your name is {self.user_name}."

            return "You haven't told me your name yet."

        if message in ["hello", "hi", "hey", "hello there"]:
            return random.choice(self.responses["greeting"])

        elif "how are you" in message:
            return random.choice(self.responses["how_are_you"])

        elif "data science" in message:
            return random.choice(self.responses["data_science"])

        elif "machine learning" in message or message == "ml":
            return random.choice(self.responses["machine_learning"])

        elif "artificial intelligence" in message or message == "ai":
            return random.choice(self.responses["ai"])

        elif "python" in message:
            return random.choice(self.responses["python"])

        elif "science" in message:
            return random.choice(self.responses["science"])

        elif "time" in message or "date" in message:
            now = datetime.now()
            return now.strftime(
                "Current date and time: %d-%m-%Y %I:%M %p"
            )

        elif "thank" in message:
            return random.choice(self.responses["thanks"])

        elif message == "help":
            return (
                "\nAvailable Commands:\n"
                "1. hello - Start a conversation\n"
                "2. python - Learn about Python\n"
                "3. ai - Learn about Artificial Intelligence\n"
                "4. ml - Learn about Machine Learning\n"
                "5. data science - Learn about Data Science\n"
                "6. date/time - Check current date and time\n"
                "7. my name is [name] - Save your name\n"
                "8. history - View conversation history\n"
                "9. exit - Close the chatbot"
            )

        elif message in ["bye", "goodbye", "exit"]:
            return random.choice(self.responses["goodbye"])

        else:
            return (
                "I'm sorry, I don't understand that yet.\n"
                "Type 'help' to see the topics I can answer."
            )

    def start(self):

        print("=" * 50)
        print("             PYTHON BASIC CHATBOT")
        print("=" * 50)

        print("Bot: Hello! I'm your Python chatbot.")
        print("Bot: Type 'help' to see available commands.")
        print("Bot: Type 'exit' to end the conversation.")

        print("-" * 50)

        while True:

            user_input = input("\nYou: ").strip()

            if not user_input:
                print("Bot: Please enter a message.")
                continue

            if user_input.lower() == "history":
                if self.chat_history:
                    print("\n--- Conversation History ---")

                    for sender, text in self.chat_history:
                        print(f"{sender}: {text}")
                else:
                    print("Bot: No conversation history available.")

                continue

            self.chat_history.append(("You", user_input))

            response = self.get_response(user_input)

            self.chat_history.append(("Bot", response))

            print("Bot:", response)

            if user_input.lower() in ["bye", "goodbye", "exit"]:
                break

        print("\n" + "=" * 50)
        print("Chatbot session ended. Thank you!")
        print("=" * 50)


if __name__ == "__main__":

    chatbot = BasicChatbot()
    chatbot.start()
