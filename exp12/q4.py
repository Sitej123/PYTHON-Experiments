#wap to draw pie chart and counter plots

import matplotlib.pyplot as plt
import numpy as np

# Pie chart
sizes = [15, 30, 45, 10]
labels = ["A", "B", "C", "D"]
colors = ["gold", "yellow", "green", "lightskyblue"]
explode = (0, 0.1, 0, 0)

plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct="%1.1f%%")
plt.title("Pie Chart")
plt.axis("equal")
plt.show()

# Contour plot
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
x, y = np.meshgrid(x, y)
z = np.sin(np.sqrt(x**2 + y**2))

contours = plt.contour(x, y, z, levels=10, cmap="viridis")
plt.clabel(contours, inline=True, fontsize=8)
plt.title("Contour Plot")
plt.colorbar()
plt.show()