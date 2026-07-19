"""
1. how big is ur data set
2. what are the names of rows

shape and columns
"""
import pandas as pd

data={
    "name":['Alice','Bob','Charlie','David','Eva'],
    "age":[25,30,35,40,45],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }
df=pd.DataFrame(data)
print(df)
print("Shape of the data frame:",df.shape)  # it will give number of rows and columns
print("Columns of the data frame:",df.columns)  # it will give column names