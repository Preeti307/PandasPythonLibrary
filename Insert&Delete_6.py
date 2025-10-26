# Insert and Delete
import pandas as pd
data = pd.DataFrame({"A":[11,12,13,14,15],"B":[10,20,30,40,50]})
print(data)
print("---------------------")
# insert column
data["C"] = [1.1,2.2,3.3,4.4,5.5]
print(data)
print("---------------------")
data.insert(1,"new",data["A"]*2)
print(data)
print("---------------------")
# insert row
data.loc[3] = [111,222,333,444]
print(data)
print("---------------------")
new_row = {"A":555,"B":999}
data = data._append(new_row,ignore_index = True)
print(data)
print("---------------------")
# Delete 
data.pop("C") # data.drop("C",axis=1,inplace=True)
print(data)
print("---------------------")
data.drop(5,axis=0,inplace=True)
print(data)