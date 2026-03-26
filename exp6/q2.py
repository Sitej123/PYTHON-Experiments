n=int(input('Enter the number:'))
dict={}
i=1
while i<=n:
    key=input('Enter the key:')
    value=input('Enter the value:')
    dict[key]=value
    i+=1

for k,v in dict.items():
    print(k,':',v)