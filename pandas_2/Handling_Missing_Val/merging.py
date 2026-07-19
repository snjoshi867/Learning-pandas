#pd.mearge(df1,df2,on="column name",how="type of join")


import pandas as pd

df_customers=pd.DataFrame({
    "customerid":[1,2,3],
    "name":["ram","aam","jam"]
})

df_od=pd.DataFrame({
   "customerid":[1,2,4],
    "nameacc":[300,400,500]
})

df_mer=pd.merge(df_customers,df_od,on="customerid",how="inner")
print(df_mer)

df_mer=pd.merge(df_customers,df_od,on="customerid",how="outer")
print(df_mer)

"""
1df=n rows

2df=m rows

m*n rows

"""