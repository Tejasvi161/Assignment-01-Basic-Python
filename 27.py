amount = int(input("Enter purchase amount: "))

if amount < 0:
    print("Invalid amount")
elif amount < 1000:
    discount = 0
elif amount < 5000:
    discount = amount * 0.05
elif amount < 10000:
    discount = amount * 0.10
else:
    discount = amount * 0.15

if amount >= 0:
    print("Discount:", discount)
    print("Final amount:", amount - discount)