def get_bot_response(user_input):
    """Function containing rule-based responses using if-elif logic."""
    # Normalize input by converting to lowercase
    user_input = user_input.lower().strip()
    
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hi!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "what is your name" in user_input:
        return "I am a simple rule-based chatbot."
    elif "help" in user_input:
        return "I can respond to basic greetings like 'hello', 'how are you', or 'bye'."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye!"
    else:
        return "I'm sorry, I don't understand that. Type 'bye' to exit."

def start_chatbot():
    """Main function to run the interactive chatbot loop."""
    print("--- Simple Rule-Based Chatbot ---")
    print("Chatbot is ready! (Type 'bye' to exit)\n")
    
    while True:
        user_msg = input("You: ")
        
        # Get bot response
        bot_msg = get_bot_response(user_msg)
        print(f"Bot: {bot_msg}")
        
        # Check for exit condition
        if "bye" in user_msg.lower():
            break

if __name__ == "__main__":
    start_chatbot()