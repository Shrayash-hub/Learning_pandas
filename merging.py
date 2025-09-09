# merging and joining are ways to combine rows from two different tables (or DataFrames) based on a related column between them

import pandas as pd

employees = pd.DataFrame({
    'EmployeeID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie']
})

departments = pd.DataFrame({
    'EmployeeID': [1, 2, 4],
    'Department': ['Sales', 'Marketing', 'HR']
})

# 'on' specifies the key column. 'how' specifies the join type.

# An inner join returns only the rows that have matching keys in both tables. It's the most common type of join.
inner_join_df = pd.merge(employees, departments, on='EmployeeID', how='inner')
print(inner_join_df)

"""  

  EmployeeID   Name Department
0           1  Alice      Sales
1           2    Bob  Marketing
"""


# A left join returns all the rows from the left table, and only the matching rows from the right table. If there's no match, the columns from the right table will have NaN (missing) values.

left_join_df = pd.merge(employees, departments, on='EmployeeID', how='left')
print(left_join_df)

# A right join is the opposite. It returns all the rows from the right table, and only the matching rows from the left.


# An outer join (or full outer join) returns all rows from both tables. It combines the results of both a left and a right join. Where there is no match in either table, you'll see NaN.
