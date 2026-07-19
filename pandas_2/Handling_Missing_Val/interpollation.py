"""
10
20
NaN
40
50

mow wht data may be there in place of NaN then it will be 30

linear

1-preserve data integrity
2-smooth trends
3-avoid data loss

interpolate()
"""

import pandas as pd

data={
    "time":[1,2,3,4,5],
    "value":[10,None,30,None,50]
    }

df=pd.DataFrame(data)
print("before interpolation: ")
print(df)

df['value']=df['value'].interpolate(methode="linear")
print(df)
#0 means app to row and 1 means app to column