def activity():
    n = int(input("Enter a number: "))
    if n >= 0:
        print("Number +ve")
        activity()
    else:
        print("Number -ve")
        return
activity()