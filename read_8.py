import pandas as pd
csv_1 = pd.read_csv("sales_data_sample.csv",encoding="latin1")
print(csv_1)
print("------------------------------------")
excel_1 = pd.read_excel("First_excel_file.xlsx")
print(excel_1)
print("------------------------------------")
json_1 = pd.read_json("sample_Data.json")
print(json_1)
print("------------------------------------")
print(excel_1.loc[1])
print("------------------------------------")
print(excel_1.loc[0,"Name"])
print("------------------------------------")
print(excel_1.loc[0,["Name","City"]])
print("------------------------------------")
excel_1 = pd.read_excel("First_excel_file.xlsx",nrows=2) # nrows = how many rows you want to print
print(excel_1)
print("------------------------------------")
excel_1 = pd.read_excel("First_excel_file.xlsx",usecols=["City"]) # usecols = how many columns you want to print
print(excel_1)
print("------------------------------------")
excel_1 = pd.read_excel("First_excel_file.xlsx",nrows=3,usecols=[1,2]) # usecols = how many columns you want to print
# excel_1 = pd.read_excel("First_excel_file.xlsx",nrows=3,usecols=["Age","City"]) # both do same work
print(excel_1)
print("------------------------------------")
csv_1 = pd.read_csv("sales_data_sample.csv",skiprows =[1],encoding="latin1") 
print(csv_1)
print("------------------------------------")
excel_1 = pd.read_excel("First_excel_file.xlsx",names=["one","two","three"]) # names = change header name
print(excel_1)
print("------------------------------------")
excel_1 = pd.read_excel("First_excel_file.xlsx",skiprows=[1,2]) # nrows = how many rows you want to print
print(excel_1)
print("------------------------------------")