#1. columns rows?
#2.what type of
#3.missing data

#info() - it shows the summary of the dataframe
#method

#we will get to know this things


#1.num of rows and columns
#2.column name
#3.data type
#4.not null things
#5.memory usage

import pandas as pd

df=pd.read_json("C:\\Users\\DELL\\Downloads\\sample_Data.json")
print(df.info())