import numpy as np

"""
Function to demonstrate various ways to access elements in a Numpy array.
Functions included:
- Accessing single elements using indices.
- Slicing arrays to access subarrays.
- Using boolean indexing to filter elements.
- Accessing elements using fancy indexing.
- Accessing elements using negative indices.

"""
np_array = np.array([[10, 20, 30, 40],[50, 60, 70, 80],[90, 100, 110, 120],[130, 140, 150, 160]])


print("Original Array:")
print(np_array)
# Accessing single element
print("\nAccessing single element at (2,3):", np_array[2, 3])
# Slicing to access subarray
print("\nSlicing to access subarray (rows 1 to 3, columns 0 to 2):")
print(np_array[1:3, 0:2])