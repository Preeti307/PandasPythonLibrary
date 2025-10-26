# read data from CSV file into a dataframe
import pandas as pd
print("CSV file:")
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
print(df)
print()

print("json file:")
df = pd.read_json("sample_Data.json")
print(df)
print()

# print("json file:")
# df = pd.read_excel("sample_Data.xlsx")
# print(df)
# print()