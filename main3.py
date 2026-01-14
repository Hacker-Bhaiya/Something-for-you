import google.generativeai as genai
import os

# OPTION 1: Simple version - prompt for API key
def chatbot_with_input():
    print("=== Option 1: Manual API Key Input ===")
    api_key = input("Enter your Gemini API key: ").strip()
    
    if not api_key:
        print("No API key provided. Exiting.")
        return
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    print("Chatbot ready! Type 'quit' to exit.")
    chat = model.start_chat(history=[])
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        
        try:
            response = chat.send_message(user_input)
            print(f"Chatbot: {response.text}")
        except Exception as e:
            print(f"Error: {e}")

# OPTION 2: Using system environment variables (no .env file)
def chatbot_with_system_env():
    print("=== Option 2: System Environment Variables ===")
    # Set this in your terminal: export GEMINI_API_KEY="your_key_here"
    api_key = os.environ.get('GEMINI_API_KEY')
    
    if not api_key:
        print("Error: Set GEMINI_API_KEY environment variable first.")
        print("Run: export GEMINI_API_KEY='your_key_here'")
        return
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    print("Chatbot ready! Type 'quit' to exit.")
    chat = model.start_chat(history=[])
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        
        try:
            response = chat.send_message(user_input)
            print(f"Chatbot: {response.text}")
        except Exception as e:
            print(f"Error: {e}")

# OPTION 3: Configuration file approach
def chatbot_with_config():
    print("=== Option 3: Configuration File ===")
    config_file = "config.txt"
    
    try:
        with open(config_file, 'r') as f:
            api_key = f.read().strip()
    except FileNotFoundError:
        print(f"Create a file called '{config_file}' with your API key")
        return
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    print("Chatbot ready! Type 'quit' to exit.")
    chat = model.start_chat(history=[])
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        
        try:
            response = chat.send_message(user_input)
            print(f"Chatbot: {response.text}")
        except Exception as e:
            print(f"Error: {e}")

# OPTION 4: Your original approach (NOT RECOMMENDED for production)
def chatbot_hardcoded():
    print("=== Option 4: Hardcoded API Key (NOT RECOMMENDED) ===")
    # Only use this for quick testing, never in production or shared code
    genai.configure(api_key="YOUR_API_KEY_HERE")
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    print("Chatbot ready! Type 'quit' to exit.")
    chat = model.start_chat(history=[])
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        
        try:
            response = chat.send_message(user_input)
            print(f"Chatbot: {response.text}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    print("Choose an option:")
    print("1. Manual API key input")
    print("2. System environment variables")
    print("3. Configuration file")
    print("4. Hardcoded (not recommended)")
    
    choice = input("Enter choice (1-4): ").strip()
    
    if choice == '1':
        chatbot_with_input()
    elif choice == '2':
        chatbot_with_system_env()
    elif choice == '3':
        chatbot_with_config()
    elif choice == '4':
        chatbot_hardcoded()
    else:
        print("Invalid choice")