#wap to plot a simple pgm using plot()

import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,25,30]
plt.plot(x,y)
plt.title("x vs y")
plt.plot(x,y,linestyle="--",color="blue")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend()
plt.grid()
plt.show()