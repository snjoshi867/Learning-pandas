"""
now if we got nan value now we have 2 ways
1.replace it with other value
2.remove it

dropna()
"""
import pandas as pd

data={
    "name":[None,'Bob','Charlie','David','Eva'],
    "age":[None,30,35,40,45],
    "salary":[None,60000,70000,80000,90000],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }

df=pd.DataFrame(data)
print(df)

print("newwwwwwwwwwwwwwwwwwwwwwww")
df.dropna(inplace=True)
print(df)
