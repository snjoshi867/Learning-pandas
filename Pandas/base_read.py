import pandas as pd

#read data from a CSV file

#df=pd.read_csv("C:\\Users\\DELL\\Downloads\\organizations-100.csv",encoding='latin1')
#df=pd.read_excel("C:\\Users\\DELL\\Downloads\\Inventory-Records-Sample-Data.xlsx",engine="openpyxl")
df=pd.read_json("C:\\Users\\DELL\\Downloads\\sample_Data.json")

print(df)


#gcsfs for reading from google cloud storage