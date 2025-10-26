# Dataframe operator and functions
# operator
import pandas as pd
import numpy as np
data = {"A":["a","b","c",None,None,None],
         1:[1,2,3,4,5,6],
        "B":["d","e","f","g","h","i"],
        "C":[None,"j","k","l",None,"m"],
        "Name":["Ram","Shayam","Sita","Gita","Sarita","Jayanti"],
        "Age":[25,45,67,78,89,34],
        "Work":["God",None,"God's wife","Bua","Chill Bua","friendly Bua"]
    } 
D = pd.DataFrame(data)
print(D)
print("----------------------")
file = D.to_csv("students.csv", index=False)
print("----------------------")
print(np.array(data[1])*5)   
print("----------------------")

# functions
print(D.head())
print("----------------------")
print(D.tail())
print("----------------------")
print(D.head(2))
print("----------------------")
print(D[1].mean())
print("----------------------")
print(D[1].median())
print("----------------------")
print(D[1].max())
print("----------------------")
print(D[1].min())
print("----------------------")
print(D.columns)
print("----------------------")
print(D["C"].count())
print("----------------------")
print(D.value_counts())
print("----------------------")
print(D[1].values)
print("----------------------")
print(D[1].sort_values())
print("----------------------")
print(D.shape)
print("----------------------")
print(D.info())
print("----------------------")
print("----------------------")

print(D.isnull())
print("----------------------")
print(D.fillna("-"))
print("----------------------")
print(D[["Name","Work"]])
print("----------------------")
print(D.iloc[2:6])  # row by index
print(D.loc[2:"Work"])   # row by label
print("----------------------")
print(D.loc[2:6,"Work"])
print("----------------------")
D["Garba"] = ["A++","A","B","B++","A+","B+"]
print(D)
print("----------------------")
D.loc[3,"Name"] = "Uma" 
print(D)
print("----------------------")
print(D.drop("Garba",axis=1))
print("----------------------")
print(D.drop(3,axis=0))
print("----------------------")
