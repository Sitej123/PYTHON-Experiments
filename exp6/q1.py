list=['apple','mango','banana','cheery','guava']
l=len(list)-1
i=l
while i>=0 and i<=l:
    print(list[i])
    i-=1
rev_list=[]
 
for i in list:
     rev_list.append(i[::-1])

print(rev_list)