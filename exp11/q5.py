#wap for sorting and loading array
import numpy as np
arr=np.array([1,2,3,4])
np_save=("my_array",arr)
loaded_arr=np.load("my_array.npy")
print("loaded_arry:",loaded_arr)
