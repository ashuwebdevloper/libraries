import matplotlib.pyplot as plt
import numpy as np

# 1. Define your data
month = np.array(["Tim", "Virat", "Rohit", "Gill"])
rain = np.array([45, 85, 70, 55])

plt.plot(month,rain)

plt.xlabel("Months")

plt.ylabel("Rainfall(mm)")


plt.title("Rainfall in a year ")

plt.show()
