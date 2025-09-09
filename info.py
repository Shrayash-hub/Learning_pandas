import pandas as pd

df = pd.read_json("sample_Data.json")

# what info() function does is it provides a concise summary of a DataFrame, including the number of non-null entries in each column, the data type of each column, and the memory usage of the DataFrame.
print("Information about the DataFrame:")
print(df.info())