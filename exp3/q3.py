a = int(input('Enter 1st nmber:'))
b = int(input('Enter 2nd nmber:'))
c = int(input('Enter 3rd nmber:'))

if a >= b and a >= c:
    greatest = a
elif b >= a and b >= c:
    greatest = b
else:
    greatest = c

print("Greatest number is:", greatest)