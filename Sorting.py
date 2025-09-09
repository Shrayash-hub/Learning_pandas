# Sorting is the process of arranging the rows in your DataFrame based on the values in one or more columns.

# The primary function for this in pandas is .sort_values().

# Its most important parameters are:

# by: The name of the column (or a list of column names) to sort by.

# ascending: A boolean (True or False). True sorts from smallest to largest (A-Z), while False sorts from largest to smallest (Z-A).

import pandas as pd

data = {'Category': ['Electronics', 'Clothing', 'Electronics', 'Books', 'Clothing'],
        'Product': ['Laptop', 'T-Shirt', 'Monitor', 'Novel', 'Jeans'],
        'Sales': [1200, 50, 800, 25, 150]}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Sort by 'Sales' from highest to lowest
df_sorted_by_sales = df.sort_values(by='Sales', ascending=False)

print("\nSorted by Sales (Descending):")
print(df_sorted_by_sales)

# Sort by 'Category' (A-Z), then by 'Sales' (High-Low)
df_multi_sorted = df.sort_values(by=['Category', 'Sales'], ascending=[True, False])

print("\nSorted by Category, then by Sales:")
print(df_multi_sorted)