#wap fot datatypes and structures in numpy
import numpy as np
arr=np.array([1,2,3],dtype="int32")
print("datatype:",arr.dtype)
arr=arr.astype("float64")
print("updated dtype:",arr.dtype)