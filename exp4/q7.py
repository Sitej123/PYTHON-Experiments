n=int(input('Enter the number: '))
a,b=0,1
i=0
print('fibonacci series is :')
while i<=n:
    print(a,end=" ")
    a,b=b,a+b
    i+=1