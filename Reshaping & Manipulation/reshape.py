"""
reshaping does not create copies

"""
import numpy as np

array_numpy = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print("Original Array:")
print(array_numpy)
reshaped_array = array_numpy.reshape(4,3)
print("Reshaped Array (4x3):")
print(reshaped_array)