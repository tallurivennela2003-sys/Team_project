age=int(input())
if age<5:
    print("ticket is free")
elif age>=5 and age<=12:
    print("child ticket(100)")
elif age>=13 and age<=59:
    print("regular ticket(200)")
else:
    print("senior citizen ticket(120)")

