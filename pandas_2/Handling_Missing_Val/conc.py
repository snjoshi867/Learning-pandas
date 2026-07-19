"""
we can work row or column wise 

vertically-row wise
horizontally - column wise

pd.concate([df1,df2],axis=0,igonore_index=True)

[df1,df2]=
axis=1

ignore_index=True

"""

import pandas as pd

df_customers=pd.DataFrame({
    "customerid":[1,2,3],
    "name":["ram","aam","jam"]
})

df_od=pd.DataFrame({
   "customerid":[1,2,4],
    "nameacc":[300,400,500]
})
 
 
df_con=pd.concat([df_customers,df_od],axis=0,ignore_index=True)
print(df_con)



