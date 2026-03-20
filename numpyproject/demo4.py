import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Cricket bat": ["SG", "BDM", "SS", "GM"],
    "MRP": [2000, 222, 222, 222225],
    "Weights_Grams": [11111, 22144, 12514, 1212]
}

df = pd.DataFrame(data)

# Create a figure with two side-by-side charts
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Chart 1: Price Comparison (Using Log Scale so small prices show up)
ax1.bar(df["Cricket bat"], df["MRP"], color='skyblue')
ax1.set_yscale('log') # THIS FIXES THE GM OUTLIER ISSUE
ax1.set_title("MRP (Log Scale)")
ax1.set_ylabel("Price")

# Chart 2: Weight Comparison
ax2.bar(df["Cricket bat"], df["Weights_Grams"], color='orange')
ax2.set_title("Weights in Grams")
ax2.set_ylabel("Grams")

plt.tight_layout()
plt.show()