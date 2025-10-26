''' Selecting & Filtering '''
# selcting specific column -> square brackets
# filtering rows -> boolean condition / boolean indexing
# combine multiple row condition

# selecting columns
# 1) select 1 column means a "series"
# 2) select 2 or more columns means "dataframe multiple columns of data"

import pandas as pd
data = {
    "Name":["Preeti","Tanishk","Shivam","Anju","Sameer","neha"],
    "Age":[19,20,21,25,18,58],
    "City":["ujjain","Bhopal","Indore","Delhi","jaipur","Maharastra"],
    "Salary":[1000000,100000,10000,12000,34000,16000]
} 
# display the dataframe
print("selecting column:")
df = pd.DataFrame(data)
print(df)
print()

print("selecting singal column(return series)")
print(f"Age : \n{df["Age"]}")
print()

print("selecting multiple column(return subset)")
print(f"Name & Age : \n{df[["Name","Age"]]}")
print()


print("rows filtering:")
high_salary = df[df["Salary"]>50000]
print(high_salary)
print()

# using and condition
print("row filtered with and condition:")
filtered = df[(df['Salary']<50000) & (df['Age']>20)]
print(filtered)
print()

# using or condition
print("row filtered with or condition:")
filtered = df[(df['Salary']<50000) | (df['Age']>20)]
print(filtered)
print()
