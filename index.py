import google.generativeai as genai
import os

genai.configure(api_key="AIzaSyCx0bTCk7YlfhioQDe_xAn48TWrW3jYCSE")
model = genai.GenerativeModel("gemini-1.5-flash")

def chat(user_message):
    if not user_message:
        return "message is required"
    try:
        
        # Generate AI response
        response = model.generate_content(user_message)
        return response.text
       

    except Exception as e:
        return {"error": str(e)}


while True:
    msg = str(input("Enter Message >> "))
    if(msg == "quit"):
        break
    ret_msg = chat(msg)
    print(ret_msg)
    