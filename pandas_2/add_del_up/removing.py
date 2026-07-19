import pandas as pd

data={
    "name":['Alice','Bob','Charlie','David','Eva'],
    "age":[25,30,35,40,45],
    "salary":[50000,60000,70000,80000,90000],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }

df=pd.DataFrame(data)
print(df)

#df.drop(column=["column_name"],inplace=True)

df.drop(columns=["city"],inplace=True)

print(df)

df.insert(3,"new",['a','b','c','d','e'])
print(df)