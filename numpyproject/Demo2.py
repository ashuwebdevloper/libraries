import numpy as np

n1 = np.array([5,10,2,0,30])
n2 = np.array([25,30,61,20])

print("Iterating array")
for a in n1:
     print(a)

print("Iterating array")
for a in n1:
    print(a)

resarr = np.concatenate((n1,n2))
print("\nAfter Joining = ", resarr)
 #dvd