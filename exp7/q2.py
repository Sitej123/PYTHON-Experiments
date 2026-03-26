m=int(input("Enter the lower range:"))
n=int(input("Enter the upper range:"))

for num in range(m,n+10):
    count=0
    for i in range(1,num+1):
        if num%i==0:
            count+=1
    if count==2:
        print(num,end=" ")
    