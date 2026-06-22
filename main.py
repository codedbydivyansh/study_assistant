import os
import google.generativeai as genai
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
    exit()

genai.configure(api_key=api_key)

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",  # replace if another model worked
    system_instruction=SYSTEM_PROMPT
)

chat = model.start_chat(history=[])

print("=" * 50)
print("🤖 AI Study Assistant")
print("=" * 50)

topic = input("\nEnter a subject or topic: ")

if not topic:
    print("Please enter a valid topic.")
    exit()

try:
    response = chat.send_message(
        f"""
        Create a study plan for {topic}.
        
        Requirements:
        - Give 5-8 important subtopics.
        - Arrange them in the recommended learning order.
        - Give a one-line description for each subtopic.
        - Keep the response concise.

        Format:
        1. Subtopic name
        2. One-line description
        3. Recommended learning order
        """
    )

    print("\nStudy Plan:\n")
    print(response.text)

except Exception as e:
    print("Error generating study plan:")
    print(e)
    exit()

question_count = 0

print("\nAsk follow-up questions about this topic.")
print("Type 'exit' or 'quit' to end the session.\n")

while True:
    question = input("Ask: ")
    
    if not question:
        continue

    if question.lower() in ["exit", "quit"]:
        break

    try:
        response = chat.send_message(question)
        print("\n" + response.text + "\n")
        question_count += 1

    except Exception as e:
        print("Error:")
        print(e)

print("\n" + "=" * 50)
print("Session Summary")
print("=" * 50)
print(f"Topic Studied   : {topic}")
print(f"Questions Asked : {question_count}")
if question_count == 0:
    print("No follow-up questions were asked.")
    
print("Thank you for using AI Study Assistant!")