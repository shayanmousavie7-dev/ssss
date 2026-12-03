import json
import random
from pathlib import Path


class Chatbot:

    def __init__(self):
        self.name:" "
        # Load university JSON file
        file_path = Path(__file__).resolve().parent / "university_data.json"

        with open(file_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

        self.responses = self.data["responses"]
        self.default = self.data["default_responses"]

        print("University data loaded successfully!")

    def get_response(self, text):
        text = text.lower().strip()

        # Search for matching keywords
        for key in sorted(self.responses, key=len, reverse=True):
            if key.lower() in text:
                return random.choice(self.responses[key])

        # Return a default answer
        return random.choice(self.default)

    def welcome(self):
        print("=" *40)
        print("university chatbot")
        print("="*40)
        return "Hello! Welcome to the University Chatbot. How can I help you?"
        return "please choie on of the word(name,description,website,address,phone,email,office hours)" 
        print("if you want i answer your question choice one of the word at up or if you dont want i answer your question please type bye or exit")
      
    def run(self):
        print(self.welcome())

        while True:
            user_input = input("You: ").strip()

            if user_input.lower() in ["exit", "bye", "quit"]:
                print("Chatbot: Goodbye! Have a great day.")
                break

            if not user_input:
                print("Chatbot: Please enter a message.")
                continue

            try:
                response = self.get_response(user_input)
                print("Chatbot:", response)

            except Exception as error:
                print("An error occurred:", error)


if __name__ == "__main__":
    bot = Chatbot()
    bot.run()