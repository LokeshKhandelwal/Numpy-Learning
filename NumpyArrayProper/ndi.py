import numpy as np

arr_1d = np.array([1,2,3])
arr_2d = np.array([[1,2,3],[2,4,6]])
arr_3d = np.array([[[1,2,3],[2,4,6],[1,5,3]]])

print(arr_1d.ndim)
print(arr_2d.ndim)
print(arr_3d.ndim)