import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[5,7,6,8,7]
plt.scatter(x,y,color="b",label="Scatter")
plt.title("Scatter plot")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend()
plt.show()
#bar plot
categories=["A","B","C","D"]
values=[3,7,8,5]
plt.bar(categories,values,color="g",label="bar Data")
plt.title("Bar Plot")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend()
plt.show()
