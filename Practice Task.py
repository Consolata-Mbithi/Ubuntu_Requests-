import numpy as np

# 1. Create an array with numbers 10 to 50
arr = np.arange(10, 51)   # includes 10, excludes 51

print("Array:", arr)

# 2. Find the maximum and minimum values
max_val = arr.max()
min_val = arr.min()

print("Maximum:", max_val)
print("Minimum:", min_val)

# 3. Multiply all elements by 3
multiplied = arr * 3
print("Array multiplied by 3:", multiplied)
