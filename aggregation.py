# Aggregation is the process of boiling down many data points into a single summary statistic. It involves grouping your data and then applying a calculation like sum(), mean(), count(), max(), or min() to each group.

# This process is often called Split-Apply-Combine:

# Split: The data is broken into groups based on some criteria (e.g., by product category).

# Apply: A function (e.g., sum()) is applied to each group.

# Combine: The results are combined into a new DataFrame.

# The main function for this in pandas is .groupby().

import pandas as pd

data = {'Category': ['Electronics', 'Clothing', 'Electronics', 'Books', 'Clothing'],
        'Product': ['Laptop', 'T-Shirt', 'Monitor', 'Novel', 'Jeans'],
        'Sales': [1200, 50, 800, 25, 150]}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)


# 1. Split the data by 'Category'
# 2. Apply the sum() function to the 'Sales' column for each group
# 3. Combine the results
category_sales = df.groupby('Category')['Sales'].sum()

print("\nTotal Sales per Category:")
print(category_sales)



# Group by category and apply multiple aggregations
category_summary = df.groupby('Category')['Sales'].agg(['sum', 'mean', 'count'])

print("\nDetailed Summary per Category:")
print(category_summary)