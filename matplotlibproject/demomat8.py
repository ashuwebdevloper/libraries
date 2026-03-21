import numpy as np
import matplotlib.pyplot as plt  # This is the key fix

a = np.arange(6)
b = [2, 3, 5, 4, 6, 9]
c = [5, 6, 9, 8, 7, 5]

plt.bar(b,c)

# Now plt.figure() will work because plt refers to matplotlib.pyplot
fig = plt.figure()
ax = plt.subplot()

ax.plot(a, b, 'k--', label='frequency')
ax.plot(a, c, 'k:', label='Period')

ax.legend(loc='upper center', fontsize='medium')

plt.show()