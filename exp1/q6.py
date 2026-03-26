#find area and perimeter of triangle

a=float(input('Enter the 1st side of triangle: '))
b=float(input('Enter the 2nd side of triangle: '))
c=float(input('Enter the 3rd side of triangle: '))

perimeter=a+b+c
s=perimeter/2
area=(s*(s-a)*(s-b)*(s-c))**0.5

print('area is:',area)
print('perimeter is:',perimeter) 