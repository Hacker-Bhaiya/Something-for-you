import google.generativeai as genai
import os
from dotenv import load_dotenv

def chatbot():
    # Load environment variables from .env file
    load_dotenv()
    
    # Get API key from environment variable
    api_key = os.getenv('AIzaSyCx0bTCk7YlfhioQDe_xAn48TWrW3jYCSE')
    
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment variables.")
        print("Please create a .env file with your API key:")
        print("GEMINI_API_KEY=your_actual_api_key_here")
        return
    
    try:
        # Configure the API
        genai.configure(api_key=api_key)
        
        # Choose a model (using the newer model name)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        print("Hello! I'm a chatbot powered by Gemini. Type 'quit' or 'exit' to end the conversation.")
        print("-" * 60)
        
        # Start a chat session
        chat = model.start_chat(history=[])
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("Chatbot: Goodbye! Have a great day!")
                    break
                
                if not user_input:
                    print("Chatbot: Please enter a message.")
                    continue
                
                # Send the user's message to the model and get a response
                response = chat.send_message(user_input)
                print(f"Chatbot: {response.text}")
                
            except KeyboardInterrupt:
                print("\n\nChatbot: Goodbye!")
                break
            except Exception as e:
                print(f"Chatbot: An error occurred: {e}")
                print("Chatbot: Please try again.")
                
    except Exception as e:
        print(f"Error initializing the chatbot: {e}")
        print("Please check your API key and internet connection.")

if __name__ == "__main__":
    chatbot()