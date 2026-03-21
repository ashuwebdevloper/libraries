import pandas as pd
import matplotlib.pyplot as plt

# 1. Ensure your data is defined correctly
data = {
    "Cricket_bat": ["SG", "BDM", "SS", "GM"],
    "MRP": [2000, 222, 222, 222225],
    "Weights_Grams": [1111, 2214, 1251, 1212] # Adjusted values for a cleaner plot
}

# Create the DataFrame
dataFrame = pd.DataFrame(data)

# 2. Plotting
# Note: Ensure the column name matches exactly ("Weights_Grams")
plt.plot(dataFrame["MRP"], dataFrame["Weights_Grams"], marker='o')

# 3. Add Labels and Title BEFORE plt.show()
plt.xlabel("BAT PRICE")
plt.ylabel("BAT WEIGHT (Grams)")

# Fixed the label syntax (removed 'label:') and used loc='left'
plt.title("BAT price depend on the bat weight", loc='left')

# 4. Display the final result
plt.show()