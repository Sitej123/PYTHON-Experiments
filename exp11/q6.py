#wap to create and work with a pandas series
import  pandas as pd
data=[10,20,30]
labels=["A","B","C"]
series=pd.Series(data,index=labels)
print("value of label b:",series["B"])