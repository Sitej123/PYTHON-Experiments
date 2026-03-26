m=int(input('Enter starting value (m):'))
n=int(input('Enter starting value (n):'))

list1=[]
for i in range(m,n+1):
    list1.append(i)
    
print('List:',list1)
total=sum(list1)
avg=total/len(list1)

largest=max(list1)
smallest=min(list1)

list2=[]
for i in list1:
    if(i%3!=0):
        list2.append(i)

print(f"the sumis {total}average is{avg}")
print(list2)