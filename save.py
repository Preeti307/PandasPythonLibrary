import pandas as pd
data = {
    "Name":["Preeti","Tanishk","Shivam"],
    "Age":[19,20,21],
    "City":["ujjain","Bhopal","Indore"]
}
df = pd.DataFrame(data)
print(df)
print()

df = pd.Series(data)
print(df)
print()
# save file in csv
df.to_csv("First_CSV_file.csv",index=False)
# save file in json
df.to_json("First_json_file.json",index=False)
# save file in excel
# df.to_excel("First_excel_file.xlsx",index=False)

