print('Enter the marks of subjects out of 50')
m1=float(input('subject1:'))
m2=float(input('subject2:'))
m3=float(input('subject3:'))
m4=float(input('subject4:'))
m5=float(input('subject5:'))

total=m1+m2+m3+m4+m5
percentage=(total/250)*100

if percentage>=90 and percentage<=100:
    print('Grade is : O')
elif percentage>=80 and percentage<=90:
    print('Grade is : E')
elif percentage>=70 and percentage<=80:
    print('Grade is : A')
elif percentage>=60 and percentage<=70:
    print('Grade is : B')
elif percentage>=50 and percentage<=60:
    print('Grade is : C')
else:
    print('Grade is F')