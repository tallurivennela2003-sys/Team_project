age = int(input("Enter your age: "))

if age < 5:
    print("Ticket is free")

elif age >= 5 and age <= 12:
    print("Child ticket (100)")

elif age >= 13 and age <= 59:
    print("Regular ticket (200)")

else:
    print("Senior citizen ticket (120)")

