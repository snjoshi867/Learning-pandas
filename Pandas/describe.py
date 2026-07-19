#1. make a data frame 

import pandas as pd

data={
    "name":['Alice','Bob','Charlie','David','Eva'],
    "age":[25,30,35,40,45],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }

df=pd.DataFrame(data)
print(df.describe())