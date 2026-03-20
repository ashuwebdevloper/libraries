import matplotlib.pyplot as plt
import pandas as pd

# 1. Ensure your data is defined correctly
data = {
    "Cricket bat": ["SG", "BDM", "SS", "GM"],
    "MRP": [2000, 222, 222, 222225],
    "Weights_Grams": [11111, 22144, 12514, 1212]  # Note the 's' at the end
}

dataFrame = pd.DataFrame(data)

# 2. Fix the Column Name Typo:
# You wrote "Weight_Grams" but your dictionary key is "Weights_Grams" (with an 's')
plt.plot(dataFrame["MRP"], dataFrame["Weights_Grams"], marker='o', color='gray')

# 3. Add Labels so the graph makes sense
plt.xlabel("Price (MRP)")
plt.ylabel("Weight (Grams)")
plt.title("Cricket Bat: Price vs Weight")

# 4. Remove plt.gray()
# plt.gray() is for colormaps in images.
# To make your line gray, use color='gray' inside the plt.plot() function above.
plt.grid()

plt.show()