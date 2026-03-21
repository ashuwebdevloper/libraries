import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame

# 1. Ensure your data is defined correctly
data = {
    "Cricket bat": ["SG", "BDM", "SS", "GM"],
    "MRP": [2000, 222, 222, 222225],
    "Weights_Grams": [11111, 22144, 12514, 1212]  # Note the 's' at the end
}


dataFrame = DataFrame(data)

plt.plot(dataFrame["MRP"], dataFrame["Weight_Grams"])
plt.show()