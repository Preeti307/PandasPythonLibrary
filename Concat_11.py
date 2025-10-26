# Concating DataFrame and Series
import pandas as pd
sr1 = pd.Series([1,2,3,4,5])
sr2 = pd.Series([11,21,31,41,51])
print(pd.concat([sr1,sr2]))
print("---------------------\n---------------------")
df1 = pd.DataFrame({"A":[1,2,3,4],"B":[12,24,36,48]})
df2 = pd.DataFrame({"A":[1,2,3,5],"B":[25,50,75,100]})
print(pd.concat([df1,df2]))
print("---------------------")
print(pd.concat([df1,df2],axis=1))




