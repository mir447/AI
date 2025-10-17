import re
import random

class CareerChatBot:
    def __init__(self):
        self.user_data = {
            "preferences": {},
            "conversation_history": []
        }
        self.career_guidance = {
            "ai": "AI careers include Machine Learning Engineer, Data Scientist, AI Researcher, and AI Product Manager. Key skills: Python, math, statistics.",
            "software engineering": "Software Engineering roles include Backend, Frontend, DevOps, and Full Stack Developer. Important: programming, algorithms, system design.",
            "data science": "Data Science involves data analysis, visualization, and predictive modeling. Roles: Data Analyst, Data Scientist, BI Developer.",
            "civil engineering": "Civil Engineering involves designing infrastructure. Roles include Structural Engineer, Site Engineer, Urban Planner.",
            "marketing": "Marketing careers include Digital Marketer, SEO Specialist, Content Strategist, Brand Manager.",
            "medicine": "Medicine roles include Doctor, Surgeon, Medical Researcher, Healthcare Administrator.",
            "finance": "Finance roles: Financial Analyst, Investment Banker, Accountant, Risk Manager.",
            "mechanical engineering": "Mechanical Engineering offers roles like Design Engineer, Quality Engineer, Manufacturing Engineer.",
            "electrical engineering": "Electrical Engineering careers include Power Engineer, Control Systems Engineer, Electronics Engineer.",
            "law": "Law careers include Lawyer, Legal Advisor, Judge, Corporate Counsel.",
            "graphic design": "Graphic Designers work on visual content, branding, and digital design tools.",
            "education": "Education field includes Teacher, Counselor, Academic Researcher, Education Consultant.",
            "psychology": "Psychology roles include Therapist, Counselor, Clinical Psychologist, Researcher."
        }

        self.greetings = ["hi", "hello", "hey", "assalamu alaikum", "salaam", "good morning", "good evening"]
        self.greeting_responses = [
            "Hello! How can I help you with your career today?",
            "Hi there! Feel free to ask me about any career guidance.",
            "Assalamu Alaikum! What career are you interested in?",
            "Hey! Ready to explore some career options?"
        ]

        self.farewells = ["bye", "goodbye", "see you", "allah hafiz", "take care", "exit"]
        self.farewell_responses = [
            "Goodbye! Wishing you success in your career!",
            "Allah Hafiz! Stay motivated and focused!",
            "See you soon! Keep aiming high!",
            "Take care! Reach out anytime for career advice."
        ]

    def remember_preference(self, key, value):
        self.user_data["preferences"][key] = value
        return f"Got it, I saved your preference: {key} = {value}."

    def get_preference(self, key):
        return self.user_data["preferences"].get(key)

    def add_to_history(self, user_message, bot_response):
        self.user_data["conversation_history"].append({"user": user_message, "bot": bot_response})

    def get_career_advice(self, field):
        field_lower = field.lower()
        advice = self.career_guidance.get(field_lower)
        if advice:
            return advice
        else:
            return (f"Sorry, I don't have career guidance info for '{field}'. "
                    "Try asking about fields like AI, Software Engineering, Data Science, Marketing, Medicine, Finance, Law, or Psychology.")

    def detect_field_from_message(self, message):
        for field in self.career_guidance.keys():
            pattern = r"\b" + re.escape(field) + r"\b"
            if re.search(pattern, message, re.IGNORECASE):
                return field
        return None

    def generate_response(self, user_message):
        user_message_lower = user_message.lower().strip()

        # Greetings
        if any(greet in user_message_lower for greet in self.greetings):
            reply = random.choice(self.greeting_responses)

        # Farewells
        elif any(farewell in user_message_lower for farewell in self.farewells):
            reply = random.choice(self.farewell_responses)

        # Set preference (allow multi-word value)
        elif user_message_lower.startswith("set preference"):
            try:
                parts = user_message.split(maxsplit=3)
                if len(parts) < 4:
                    raise ValueError
                key = parts[2]
                value = parts[3]
                reply = self.remember_preference(key, value)
            except ValueError:
                reply = "Please use the format: Set preference <key> <value>"

        # Ask for preferences
        elif user_message_lower.startswith("what is my preference"):
            try:
                parts = user_message.split(maxsplit=3)
                if len(parts) < 4:
                    raise ValueError
                key = parts[3]
                pref = self.get_preference(key)
                if pref:
                    reply = f"Your preference for '{key}' is '{pref}'."
                else:
                    reply = f"You haven't set a preference for '{key}'."
            except ValueError:
                reply = "Please use the format: What is my preference <key>"

        # Career questions
        elif any(kw in user_message_lower for kw in ["career", "job", "work", "role", "how to become", "how to get"]):
            field = self.detect_field_from_message(user_message)
            if field:
                reply = self.get_career_advice(field)
            else:
                reply = ("Could you please specify the career field you're interested in? "
                         "Examples: AI, Software Engineering, Data Science, Marketing, Medicine, Finance, Law, Psychology.")

        else:
            reply = ("I'm here to help with career guidance. "
                     "You can say things like 'Tell me about AI careers', "
                     "'How to become a data scientist', or simply greet me!")

        self.add_to_history(user_message, reply)
        return reply


# Add this function to enable importing and getting chatbot responses easily
_bot_instance = CareerChatBot()

def chatbot_response(user_message: str) -> str:
    """
    Simple wrapper function to generate response from a single CareerChatBot instance.
    """
    return _bot_instance.generate_response(user_message)


if __name__ == "__main__":
    print("Welcome to Career Guidance ChatBot! Type 'exit' to quit.")
    bot = CareerChatBot()  # Create bot instance ONCE
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "exit":
            print("Bot: Goodbye! Good luck with your career.")
            break
        response = bot.generate_response(user_input)  # Reuse the same bot instance
        print(f"Bot: {response}")