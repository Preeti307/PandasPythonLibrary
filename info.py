'''
1.columns,row?
2.what type of?
3.missing data?

-> info() method
1) number of row and columns
2) column name
3) int64 float64 object et
4) non null count
5) memory usage of the data fram
'''
import pandas as pd
df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
print("Displaying the info of the data set:")
print(df.info())
print()