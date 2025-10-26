# Arithmetic operation
import pandas as pd
data = pd.DataFrame({"A":[11,12,13,14,15],"B":[10,20,30,40,50]})
print((data["A"] + data["B"]))  # Direct print
print("------------------")
data["Add"] = data["A"] + data["B"]  # add new column
print(data)
print("------------------")
data["Condition_1"] = data["A"] >=13
print(data)
print("------------------")
data["Condition_2"] = (data["A"] > 12) & (data["A"] < 14)
print(data)
print("------------------")
print(data[(data["A"] > 12) & (data["A"] < 14)])