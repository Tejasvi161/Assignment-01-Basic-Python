password = input("Enter your password: ")

if len(password) >= 8 and any(ch.isdigit() for ch in password):
    print("Valid password")
else:
    print("Invalid password")
    print("Password must have 8 characters and one digit")