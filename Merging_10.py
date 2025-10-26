# merging with DataFrame
import pandas as pd
df1 = pd.DataFrame({"A":[1,2,3,4],"B":[12,24,36,48]})
df2 = pd.DataFrame({"A":[1,2,3,4],"C":[25,50,75,100]})
df3 = pd.DataFrame({"A":[1,2,3,5],"C":[16,32,48,64]})
df4 = pd.DataFrame({"A":[1,2,3,5],"B":[15,30,45,60]})

print(pd.merge(df1,df2,on="A"))
print("-----------------")
print(pd.merge(df1,df3,on="A")) 
print("-----------------")
print(pd.merge(df1,df3,how="outer"))
print("-----------------")
print(pd.merge(df1,df4,on="A",how="outer")) #if two attributes have same name
