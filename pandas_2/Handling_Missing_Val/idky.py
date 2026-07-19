import pandas as pd

data={
    "name":["soham","rohan","mohan"],
    "age":[22,22,36],
    "salary":[10000,40000,30000]
}

df=pd.DataFrame(data)
grupped=df.groupby(["age","name"])["salary"].sum()
print(grupped)