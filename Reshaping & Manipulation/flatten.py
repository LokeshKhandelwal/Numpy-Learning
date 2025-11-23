"""

IMPORTAL


ravel()->retuns view
flatten()->returns copy

"""

import numpy as np

array_numpy = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("Original Array:")
print(array_numpy)
raveled_array = array_numpy.ravel()
print("Raveled Array (view):")
print(raveled_array)
flattened_array = array_numpy.flatten()
print("Flattened Array (copy):")
print(flattened_array)