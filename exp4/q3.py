import math

a = int(input('Enter 1st nmber:'))
b = int(input('Enter 2nd nmber:'))
c = int(input('Enter 3rd nmber:'))

i=1
grt= a if a<b and a<c else b if b<a and b<c else c
while i<=grt:
    if a%i==0 and b%i==0 and c%i==0:
        gcd=i
    i+=1
print('Gcd is:',gcd)