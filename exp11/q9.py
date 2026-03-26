#create and calculate the corelation between columnss in a database
import pandas as pd
data={
    "Math":[70,80,90,40,50],
    "Eng":[50,60,70,30,50],
    "Science":[70,80,90,50,50]
}
df=pd.DataFrame(data)
print("Dataframe")
print(df)

corelation=df.corr()
print("corelation matrix:")
print(corelation)