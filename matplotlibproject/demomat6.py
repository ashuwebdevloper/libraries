import matplotlib.pyplot as plt
import numpy as np

# 1. Corrected 'arrange' to 'arange'
# 2. Match the size of 'a' to the length of 'b' and 'c' (which is 6)
a = np.arange(6)
b = [2, 3, 5, 4, 6, 9]
c = [5, 6, 9, 8, 7, 5]

# Create the figure and axis
fig, ax = plt.subplots()

# 3. Use 'label' (singular) instead of 'labels'
ax.plot(a, b, label='Freq')
ax.plot(a, c, label='Period')

# 4. Add the legend and show
ax.legend()
plt.show()