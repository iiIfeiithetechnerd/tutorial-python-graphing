import matplotlib.pyplot as plt
import numpy as np

watch_hours = np.array([6, 9, 15, 22, 54, 77, 88, 106, 122, 134, 105, 1000000, -900])
x1 = np.array([99, 76, 54, 43, 111, 24, 1.6, 77, 88, 98, 170, 200, 300])

print("Watch hours: " + str(watch_hours))
print("Some random variable", str(x1))

plt.scatter(watch_hours, x1)
plt.tight_layout()
plt.savefig("tutorial_plot.png")
plt.show()