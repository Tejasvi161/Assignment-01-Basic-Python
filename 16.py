num = int(input("Enter a number: "))

if num >= 100 and num <= 999:
    print("Three-digit number")
elif num <= -100 and num >= -999:
    print("Three-digit number")
else:
    print("Not a three-digit number")