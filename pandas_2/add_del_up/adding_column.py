#adding column to  DataFrame in pandas
import pandas as pd

data={
    "name":['Alice','Bob','Charlie','David','Eva'],
    "age":[25,30,35,40,45],
    "salary":[50000,60000,70000,80000,90000],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }

df=pd.DataFrame(data)

#square brackets df['new_column']=data

print(df)

df["bonus"]=df['salary']*0.1
print(df)

#insert method
#df.insert(location,"column_name",data)

df.insert(0,"emp_ID",[1001,1002,1003,1004,1005])
print(df)