side1 = int(input("Enter length of side 1 of a triangle: "))
side2 = int(input("Enter length of side 2 of a triangle: "))
side3 = int(input("Enter length of side 3 of a triangle: "))

if side1 == side2 and side1 == side3:
    print("Its a equilateral triangle")
elif side1 == side2 or side1 == side3 or side2 == side3:
    print("Its a isosceles triangle")
else:
    print("Its a scalene triangle")



