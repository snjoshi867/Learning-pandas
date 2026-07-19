"""
NaN - not a number
None - for object data types

isnull()
True - NaN is missing
False - value is present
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

print(df.isnull())

#now to kn the number of none value we can use isnull().sum
print(df.isnull().sum())
