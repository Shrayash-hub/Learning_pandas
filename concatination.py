# Concatenation is the process of physically "gluing" or "stacking" DataFrames together, either vertically (one on top of the other) or horizontally (side-by-side).

# The primary function for this in pandas is pd.concat().

import pandas as pd

# Report for January
df_jan = pd.DataFrame({
    'Product': ['Laptop', 'Mouse'],
    'Sales': [1200, 75]
})

# Report for February
df_feb = pd.DataFrame({
    'Product': ['Laptop', 'Keyboard', 'Monitor'],
    'Sales': [1150, 120, 850]
})

# Concatenate the two DataFrames vertically
combined_df = pd.concat([df_jan, df_feb])

print(combined_df)

### Fixing the Index
#The repeated index (0, 1, 0, 1, 2) can be problematic. The easiest way to fix this is with the ignore_index=True parameter, which creates a new, continuous index.


# Concatenate and create a new clean index
combined_df_clean = pd.concat([df_jan, df_feb], ignore_index=True)

print(combined_df_clean)



employee_names = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie']
}, index=[1, 2, 3]) # Index is EmployeeID

employee_salaries = pd.DataFrame({
    'Salary': [70000, 80000, 65000]
}, index=[1, 2, 3]) # Index is also EmployeeID


# Concatenate horizontally
employee_details = pd.concat([employee_names, employee_salaries], axis=1)

print(employee_details)