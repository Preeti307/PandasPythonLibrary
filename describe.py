# describe() function
import pandas as pd
data = {
    "Name":["Preeti","Tanishk","Shivam","Anju","Sameer","neha"],
    "Age":[19,20,21,25,36,58],
    "City":["ujjain","Bhopal","Indore","Delhi","jaipur","Maharastra"],
    "Salary":[1000000,100000,10000,12000,340000,16000]
}
print("Simple dataframe:")
x = pd.DataFrame(data)
print(x)
print("Descriptive statistics")
print(x.describe())