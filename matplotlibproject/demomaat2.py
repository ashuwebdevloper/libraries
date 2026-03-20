import matplotlib.pyplot as plt  # Changed from 'import matplotlib'
import pandas as pd

data = {
    "Cricket bat": ["SG", "BDM", "SS", "GM"],
    "MRP": [2000, 222, 222, 222225],
    "Weights_Grams": [11111, 22144, 12514, 1212]  # Note the 's' in Weights
}

dataFrame = pd.DataFrame(data)

# Fixed the column name to match the dictionary above ("Weights_Grams")
plt.plot(dataFrame["MRP"], dataFrame["Weights_Grams"], marker='o')

# Adding labels makes the graph much easier to understand
plt.xlabel("Price (MRP)")
plt.ylabel("Weight (Grams)")
plt.title("Cricket Bat: Price vs Weight")

plt.show()