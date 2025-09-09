# about head() and tail() functions

# head() function is used to get the first n rows of a DataFrame. By default, it returns the first 5 rows, but you can specify a different number by passing an integer argument to the function.

# tail() function is used to get the last n rows of a DataFrame. By default, it returns the last 5 rows, but you can specify a different number by passing an integer argument to the function.

import pandas as pd

df = pd.read_json("sample_Data.json")

print("First 10 rows of the DataFrame:")
print(df.head(10))  # Display the first 5 rows

print("\nLast 10 rows of the DataFrame:")
print(df.tail(10))  # Display the last 5 rows

