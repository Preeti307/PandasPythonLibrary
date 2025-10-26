# replace() function
import pandas as pd
data = {
    "Name":["Preeti Khatri","Tanishk","Shivam"],
    "Age":[19,20,21],
    "City":["ujjain","Bhopal","Indore"]
}
df = pd.DataFrame(data)
print(df)
print("------------------")
rp = df.replace("Preeti","Sameer") # yaha Preeti Khatri likha hai isliye replace nhi hoga 
print(rp)
print("------------------")
rp = df.replace("Preeti","Sameer",regex=True) # regex only Preeti ko match karega or replace kar dega
print(rp)
print("------------------")
rp = df.replace(to_replace="Shivam",value="Sameer")  # ye bhi bas Shivam ko replace karega agar aage Maru likha hota to replace nhi karta 
print(rp)
print("------------------")
rp = df.replace(to_replace="Preeti",value="Sameer",regex=True)  # regex only Preeti ko match karega or replace kar dega
print(rp)
print("------------------")
df["Age"].replace(21,19,regex=True,inplace=True)  # if you want to replace data directly in real df so you will have to use inplace=True
print(df)
print("------------------")