import pandas as pd

data={
    "name":['Alice','Bob','Charlie','David','Eva'],
    "age":[25,30,35,40,45],
    "salary":[50000,60000,70000,80000,90000],
    "city":['New York','Los Angeles','Chicago','Houston','Phoenix']
    }

df=pd.DataFrame(data)
print(df)

#.loc[]
#df.loc[row_index,"new_column"]=new_values

df.loc[0,"salary"]=100000
print(df)

#inc slary by 5%
df['salary']=df['salary']*1.05
print(df)