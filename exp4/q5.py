n=int(input('Enter the number: '))
N=n
sum=0
while n!=0:
    sum=sum*10+n%10
    n//=10
    
print('Palindrom') if N==sum else print('Not palindrom')