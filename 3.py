import matplotlib.pyplot as plt
import numpy as np

x = np.arange(2, 11, 2)
y = 2 * x + 3

# plt.plot(x, y)
# plt.title("Simple Line Plot")
# plt.plot(x, y, color='green', linestyle='-.', marker='*')
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.show()

# Formatting
plt.figure(figsize=(6, 3))
plt.title("Line Plot")
plt.plot(x, y, 'ro', label="Y = 2X + 3", linewidth=4)
plt.legend()
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis([0, 10, 0, 50])
plt.xticks(ticks=x, labels=x, rotation=45)
plt.show()
