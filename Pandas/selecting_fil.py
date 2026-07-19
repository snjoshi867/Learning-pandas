"""

1.select specific rows
2.filter raws
3.combine multiple conditions

we use 
square brackets and boolean conditions

selecting columns
1.a series
2.data frame multiole colums of data

colums=df['colum_name']  # series
subset=df["column1","column2"]

filtering rows
boolean conditions

#based on a single condition
filtered=df[df['column_name'] condition]

#combine multiple conditions
filterd=df[(df['column1'] condition) & (df['column2'] condition)]
"""

import pandas as pd

data={
    "name":['Alice','Bob','Charlie','David','Eva'],
    "age":[25,30,35,40,45],
    "salary":[50000,60000,70000,80000,90000],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }

df=pd.DataFrame(data)
print("Sample DataFrame:")
print(df)
print("Name (single column return series)")

print(df["name"])
print(df["age"])
print(df[["name","city"]])

f=df[df['age']>30]
print(f)

g=df[(df['age']>30) & (df['salary']>75000)]
print(g)