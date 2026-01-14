import google.generativeai as genai
import pyttsx3

# Set up Gemini API
genai.configure(api_key="AIzaSyCw8xqzmbbdu-JwTNNG3OEqcohWzpzLcGc")
model = genai.GenerativeModel("gemini-1.5-flash")
chat = model.start_chat()

# Initialize pyttsx3 once
engine = pyttsx3.init()

# Fix settings
engine.setProperty('rate', 200)
engine.setProperty('volume', 1.0)  # Fixed typo from 'volmume'

print("🤖 Gemini Chatbot started! Type 'exit' to quit.\n")

while True:
    try:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("👋 Goodbye!")
            break

        response = chat.send_message(user_input)
        out = response.text.strip()

        print("Gemini:", out)

        # 🔊 Speak immediately
        engine.stop()          # Clear any previous queued speech
        engine.say(out)
        engine.runAndWait()    # Speak and wait — happens immediately after print

    except Exception as e:
        print("❌ Something went wrong.")
        print("Error:", str(e))
