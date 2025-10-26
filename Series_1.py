'''
Series -> pd.Series() 
'''

import pandas as pd
import numpy as np
l = [1,2,3,4,5]
t = (11,12,13,14,15)
d = {
    "a":["Apple","Abhimanyu"],
    "b":["Banana","Bheem"],
    "c":["Car","Chand"]
}
s = {"Ram","Shiv","All gods"}
arr = np.array([14,28,42,56,70])

# list in series form 
new_l = pd.Series(l)
print(new_l)
print("--------------------")

# list in series form 
new_l1 = pd.Series(l,index=["x","y","z","xx","yy"])
print(new_l1)
print("--------------------")

# tuple in series form
new_t = pd.Series(t)
print(new_t)
print("--------------------")

# dictionary in series form 
new_d = pd.Series(d)
print(new_d)
print("--------------------")

# dictionary in series form 
new_d1 = pd.Series(d,name="yaar")
print(new_d1)
print("--------------------")

# sets in series form
new_s = pd.Series(list(s))
print(new_s)
print("--------------------")

# array in series form
new_arr = pd.Series(arr , index=["14*1","14*2","14*3","14*4","14*5"])
print(new_arr)
print("--------------------")
print(new_arr.index)
print("--------------------")

print(new_arr.values)
print("--------------------")

print(new_arr.value_counts())
print("--------------------")

print(new_arr.last_valid_index())
print("--------------------")

print(new_arr.sort_values())
print("--------------------")

print(new_arr.first_valid_index())
print("--------------------")

# change by index
new_arr[0] = 90
print(new_arr)
print("--------------------")

# change by label
new_arr.loc["14*4"] = 100
print(new_arr)
print()

