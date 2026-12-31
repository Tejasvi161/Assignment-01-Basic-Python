username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "12345":
    print("Login successful")
elif username != "admin":
    print("Incorrect username")
else:
    print("Incorrect password")