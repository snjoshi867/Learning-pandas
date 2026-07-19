import pandas as pd

data={
    "name":['Alice','Bob','Charlie'],
    "age":[25,30,35],
    "city":['New York','Los Angeles','Chicago']
}

df=pd.DataFrame(data)
print(df)

df.to_csv("C:\\Users\\DELL\\Downloads\\output.csv",index=False)
df.to_excel("C:\\Users\\DELL\\Downloads\\output.xlsx",index=False,engine="openpyxl")
df.to_json("C:\\Users\\DELL\\Downloads\\output.json",orient='records',lines=True)
