# series & DataFeame
import numpy as np
import pandas as pd

# Creating a Series
s = pd.Series([10, 20, 30, 40])
print(s)
print()

# Creating a DataFrame
data = {'Name': ['Preeti', 'Tanishk', 'Shivam'], 
        'Age': [19, 20, 21],
        "Salary":[10000000,20000,50000]}
df = pd.DataFrame(data)
print(df)
print()
print(df['Name'])
print()
print(df.loc[0, 'Name'])         # row 0, column 'Name'
print()
print(df.loc[0, ['Name','Age']]) 
print()
print(df.loc[0:1, ['Name','Age']]) # first 2 rows, Name and Age columns
print()
print(df['Salary']) 
print()

df = pd.Series(data)
print(df)
print()

# from list of list
data = [['Preeti', 19, 'Ujjain'], ['Tanishk', 20, 'Bhopal']]
df = pd.DataFrame(data, columns=['Name', 'Age', 'City'])
print(df)
print()

# from Numpy array
arr = np.array([[19, 1000], [20, 2000]])
df = pd.DataFrame(arr, columns=['Age', 'Salary'])
print(df)
print()

