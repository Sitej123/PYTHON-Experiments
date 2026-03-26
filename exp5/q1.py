list=[]
a, b = 0, 1

print("Fibonacci series between 0 and 1000:")
for i in range(1000):   
    if a > 1000:
        break
    list.append(a)
    print(a, end=" ")
    a, b = b, a + b
    
sum=0
for i in list:
    if i%2==0:
        sum+=i
        
print('\nSum of the even valued terms are:',sum)