def rev(str):
    print("Reverse is:")
    for i in str[::-1]:
        print(i,end=" ")
        
string=input("Enter a string:")
rev(string)