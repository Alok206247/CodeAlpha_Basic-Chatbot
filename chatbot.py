# Basic chatbot
# Rule-based chatbot using if-elif-else,functions,loops, and I/O

def chatbot_response(user_choice):
    user_choice = user_choice.lower()

    if "hello" in user_choice or "hii" in user_choice:
        return "Hello! How can I help you?"
    
    elif "how are you doing?" in user_choice:
        return "I'm doing very well. Thanks for asking."
    
    elif "what is your name?" in user_choice:
        return "I'm simple chatbot created by you"
    
    elif "what are you doing?" in user_choice:
        return "I'm chatting with you."
    
    elif "bye" in user_choice:
        return "Goodbye! have a good day."
    
    else:
        return "Sorry, I didn't understand that."
    
print("Welcome to our chatbot")
print("Chatbot : Hello! Type something(type 'bye' to exit)")


while(True):
    user = input("you : ")

    response = chatbot_response(user)
    print("chatbot:", response)

    if "bye" in user.lower():
        break