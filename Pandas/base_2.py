#1- und the data set
#2- identify the problem
#3- plan next steps

# how to see rows by pandas ?

# like i wanna see the starting 5 rows or anything like that

# we have to use head() and tail() functions

# head(n) - it shows starting 5 rows by default
# tail(n) - it shows last 5 rows by default

import pandas as pd

#read data from a CSV file

#df=pd.read_csv("C:\\Users\\DELL\\Downloads\\organizations-100.csv",encoding='latin1')
#df=pd.read_excel("C:\\Users\\DELL\\Downloads\\Inventory-Records-Sample-Data.xlsx",engine="openpyxl")
df=pd.read_json("C:\\Users\\DELL\\Downloads\\sample_Data.json")

print(df.head(10))  # it will show starting 10 rows


