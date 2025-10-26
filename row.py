# head() -> print stating five rows by default
# tail() -> print last five rows by default
# head(n)/head(8) -> print starting 8 rows
# tail(n)/tail(10) -> print last 10 rows
import pandas as pd
print("head and tail:")
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
print(df.head())
print(df.tail())
print()
print(df.head(2))
print(df.tail(9))
print()