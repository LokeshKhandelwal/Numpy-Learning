"""
Fuction to demonstrate aggregation operations on a Numpy array.

Functions included:
- np.sum: Returns the sum of all elements in the array.
- np.mean: Returns the mean of all elements in the array.
- np.max: Returns the maximum value in the array.
- np.min: Returns the minimum value in the array.
- np.std: Returns the standard deviation of the elements in the array.
- np.var: Returns the variance of the elements in the array.
- np.prod: Returns the product of all elements in the array.

"""


import numpy as np

array_numpy = np.array([1,2,3,2,3,65,1,7,91])

print("Array:")
print(array_numpy)
print("Sum:", np.sum(array_numpy))
print("Mean:", np.mean(array_numpy))
print("Max:", np.max(array_numpy))
print("Min:", np.min(array_numpy))
print("Standard Deviation:", np.std(array_numpy))
print("Variance:", np.var(array_numpy))
print("Product:", np.prod(array_numpy))

