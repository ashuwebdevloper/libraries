import matplotlib.pyplot as plt
import numpy as np

a = np.arange(6)
b = [2, 3, 5, 4, 6, 9]
c = [5, 6, 9, 8, 7, 5]

fig = plt.figure()
ax = plt.subplot()

# Fix: Use '--' for dashed and ':' for dotted to distinguish them
ax.plot(a, b, 'k--', label='frequency')
ax.plot(a, c, 'k:', label='Period') # Changed '---' to ':' for a dotted line

# This works great for centering the legend at the top
ax.legend(loc="upper center", ncol=2)
plt.title("Frequency of a Signal")

plt.show()