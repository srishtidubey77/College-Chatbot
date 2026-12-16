
import aiml

# Create chatbot
bot = aiml.Kernel()

# Load AIML knowledge base
bot.learn("college_chatbot.aiml")

# Welcome message
print("\n========================================")
print("       COLLEGE ENQUIRY CHATBOT")
print("========================================")
print("\nBot: Hi! Welcome to P.E.S. Modern College of Engineering!")
print("Bot: How can I help you today?")
print("\nYou can ask me about courses, fees and college information.")
print("Type 'exit' to close the chatbot.\n")

# Chatbot conversation
while True:

    question = input("You: ")

    if question.lower().strip() == "exit":
        print("\nBot: Thank you for contacting us!")
        print("Bot: Have a great day. Goodbye!")
        break

    # Get response from AIML
    answer = bot.respond(question)

    # If no matching answer is found
    if answer == "":
        answer = "Sorry, I don't have information about that. Please try asking about courses, fees or college details."

    print("Bot:", answer)