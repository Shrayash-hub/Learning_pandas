'''
1- how big is the dataset
2- what are the name of clms

'''

# shape is a attribute that returns a tuple representing the dimensionality of the DataFrame. It provides information about the number of rows and columns in the DataFrame.

# columns is a attribute that returns the column labels of the DataFrame as an Index object. It provides a way to access and manipulate the column names of the DataFrame.

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "frank", "raj", "simran"],
    "Age": [24, 27, 22, 32, 29, 30, 28, 26],
    "salary": [50000, 60000, 55000, 70000, 65000, 62000, 58000, 59000],
    "performance_score": [3, 4, 5, 2, 4, 3, 5, 4]
}

df = pd.DataFrame(data)
print("sample data")
print(df)


print("shape of the dataframe")
print(df.shape)  # Output: (8, 4) - 8 rows and 4 columns

print("columns of the dataframe")
print(df.columns)  # Output: Index(['Name', 'Age', 'salary', 'performance_score'], dtype='object')