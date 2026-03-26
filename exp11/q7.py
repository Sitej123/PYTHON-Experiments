#wap to create a dataframe and manipulate it
import pandas as pd
data={
    "NAme":["Alice","Bob","Charlie"],
    "Age":[20,25,30],
    "City":["New York","San Francisco","Los Angeles"]
}
df=pd.DataFrame(data)
print("DataFRame:\n")
print(df)
print("\n Age COlumn")
print(df["Age"])
print("row at index1:\n")
print(df.iloc[1])