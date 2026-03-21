import matplotlib.pyplot as plt
import numpy as np

# 1. Define your data
cric = np.array(["Tim", "Virat", "Rohit", "Gill"])
scores = np.array([45, 85, 70, 55])

# 2. Create a Pie Chart
# First argument is the numbers (scores)
# 'labels' assigns the names
# 'wedgeprops' is used to set the edge color
plt.pie(scores, labels=cric, colors=['skyblue', 'orange', 'lightgreen', 'pink'],
        wedgeprops={'edgecolor': 'navy'}, autopct='%1.1f%%')

# 3. Add a title
plt.title("Match Performance Contribution")

# 4. Display
plt.show()