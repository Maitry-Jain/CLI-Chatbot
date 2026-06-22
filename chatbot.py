from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
api_key=os.getenv("API_KEY")
client=genai.Client(api_key=api_key)
print("Chatbot")
print("type 'exit' to quit\n")
while True:
    user_input=input("You: ")
    if user_input.lower()== "exit":
        print("Goodbye!")
        break
    try:
        response=client.models.generate_content(model="gemini-2.5-flash",contents=user_input)
        print("Gemini:",response.text)
        print()
    except Exception as e:
        print("Error:",e)