ch = input("Enter a character: ")

if ch.isupper() and len(ch) == 1:
    print("Uppercase")
elif ch.islower() and len(ch) == 1:
    print("Lowercase")
else:
    print("Not an alphabet")