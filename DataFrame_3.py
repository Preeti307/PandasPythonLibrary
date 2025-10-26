# dataframe
# pd.DataFrame()

import pandas as pd
d = {"a":["A","B","C",None,None],
     1:[1,2,3,4,5]} 
print(pd.DataFrame(d))
print("-----------------------")
d1 = {"a":["A","B","C",None,None],
     1:[1,2,3,4,5]} 
print(pd.DataFrame(d1,index=["one","two","three","four","five"]))
print("-----------------------")
print(d1.values())
print("-----------------------")
print(d1.items())