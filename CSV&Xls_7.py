import pandas as pd
data = {
    "Name":["Preeti","Tanishk","Shivam"],
    "Age":[19,20,21],
    "City":["ujjain","Bhopal","Indore"]
}
df = pd.DataFrame(data)
print(df)
print("------------------")

# save file in csv
df.to_csv("11111_CSV_file.csv",index=False)
# save file in json
df.to_json("22222_json_file.json",index=False)
# save file in excel
df.to_excel("33333_excel_file.xlsx",index=False)
