import math

a = float(input('Enter 1st coefficient values:'))
b = float(input('Enter 2nd coefficient values:'))
c = float(input('Enter 3rd coefficient values:'))

D = b**2 - 4*a*c

if D > 0:
    x = (-b + math.sqrt(D)) / (2*a)
    y = (-b - math.sqrt(D)) / (2*a)
    print("Two real roots:", x, "and", y)
elif D == 0:
    x = -b / (2*a)
    print("One real root:", x)
else:
    print("No real roots.")