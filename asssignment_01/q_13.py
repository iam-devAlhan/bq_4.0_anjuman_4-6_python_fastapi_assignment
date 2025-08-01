num1 = int(input("Enter no.1 : "))
num2 = int(input("Enter no.2 : "))
num3 = int(input("Enter no.3 : "))

if (num1 > num2) and (num1 > num3):
    print("No.1 is greatest")
elif (num2 > num3) and (num2 > num1):
    print("No.2 is greatest")
elif (num3 > num1) and (num3 > num2):
    print("No.3 is greatest")
else:
    print("All are equal")



