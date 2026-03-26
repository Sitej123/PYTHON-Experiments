#wap for ndarray object ,indexing and slicing
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print("array:\n",arr)
arr1=np.array([[10,20,30],[40,50,60]])
print("element at (0,1)",arr1[0,1])#indexing
print("row 1",arr[1,:])#slicing rows
print("row 2:",arr[:,2])#slicing columns