num = input("Enter number: ")

if isinstance(num, int):
    print("Its an integer")
elif isinstance(num, float):
    print("Its a float")
else:
    print("Its a default str")
