def SimpleInterest(p,t,r):
    si=p*t*r/100
    return si

p=int(input("Enter the principle amount:"))
t=int(input("Enter the time:"))
r=int(input("Enter the rate of interest:"))

print("Simple interest is :",SimpleInterest(p,t,r))