import matplotlib.pyplot as plt
import numpy as np

x = np.arange(2, 11, 2)
y = 2 * x + 3

plt.plot(x, y)
plt.title("Simple Line Plot")
plt.plot(x, y, color='green', linestyle='-.', marker='o')
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()
