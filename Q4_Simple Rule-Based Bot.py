def adtech_bot(msg: str) -> str:
    msg = msg.lower()
    
    if msg == "hello":
        return "Hi! Welcome to AdTech Digital."
    elif msg == "service":
        return "We offer backend, frontend, and automation services."
    elif msg == "bye":
        return "Thanks! See you soon."
    else:
        return "Sorry, I didn’t understand."
    
while True:
    user_input = input("You: ")
    response = adtech_bot(user_input)
    print("Bot:", response)
    if user_input.lower() == "bye":
        break