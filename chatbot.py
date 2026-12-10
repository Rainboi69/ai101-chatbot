print("Hi! I'm the support bot. Type 'quit' to exit.")

while True:
    message = input("You: ").lower()

    if message.strip() == "quit":
        print("Bot: Goodbye!")
        break

    if "password" in message:
        reply = "Sounds like a login problem. Have you tried the 'Forgot password' link?"
    elif "refund" in message:
        reply = "I can help with refunds. What's your order number?"
    elif "shipping" in message:
        reply = "Let's check on your delivery. When did you place the order?"
    elif "cancel" in message:
        reply = "I can help you cancel. Is it an order or a subscription?"
    else:
        reply = "I'm not sure how to help with that. Can you rephrase?"

    print("Bot:", reply)