# chatbot.py

import google.generativeai as genai
import os
import pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate',200)
engine.setProperty('volume',1)

GEMINI_API_KEY = "AIzaSyCw8xqzmbbdu-JwTNNG3OEqcohWzpzLcGc"
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

chat = model.start_chat()

print("🤖 Gemini Chatbot started! Type 'exit' to quit.\n")

while True:
    try:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("👋 Goodbye!")
            break

        response = chat.send_message(user_input)
        out = response.text.strip()
        print("Gemini:",out)
        engine = pyttsx3.init()
        engine.setProperty('rate', 200)
        engine.setProperty('volume', 1.0)
        engine.say(out)
        engine.runAndWait()

    
    except Exception as e:
        print("❌ Something went wrong. Please check your internet or API key.")
        print("Error:", str(e))
    