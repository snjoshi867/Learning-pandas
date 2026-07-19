#soring data
#like i wanna sort according to alphabets

#df.sort_values(by="column_name",True/False,inplace=True)


import pandas as pd

data={
    "name":["ram","om","aum","soham"],
    "age":[22,23,90,3],
    "salary":[1000000,10,1900000,6000]
}

df=pd.DataFrame(data)

df.sort_values(by="age",ascending=False,inplace=True)
print(df)