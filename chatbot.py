message = input("Describe your problem: ").lower()

if "password" in message or "log in" in message:
    print("Category: Account")
elif "refund" in message:
    print("Category: Billing")
else:
    print("Category: Other")