import numpy as np

arr_1d = np.array([1.2,2.4,3.0])

print(arr_1d.dtype)
int_arr = arr_1d.astype(int)

print(int_arr)
print(int_arr.dtype)