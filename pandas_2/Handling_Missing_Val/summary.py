"""
df.[column name].mean()
.sum()...
"""

import pandas as pd

data={
    "name":["ram","om","aum","soham"],
    "age":[22,23,90,3],
    "salary":[1000000,10,1900000,6000]
}

df=pd.DataFrame(data)

print(df["age"].sum())
print(df['age'].mean())