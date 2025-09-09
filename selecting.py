# 1 = selcting specific clms
# 2- filter rows based on conditions
# 3- combine multiple conditions

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "frank", "raj", "simran"],
    "Age": [24, 27, 22, 32, 29, 30, 28, 26],
    "salary": [50000, 60000, 55000, 70000, 65000, 62000, 58000, 59000],
    "performance_score": [3, 4, 5, 2, 4, 3, 5, 4],
    "Sales": [150, 250, 300, 400, 180, 220, 330, 290],
    "Profit": [20, 60, 80, 90, 30, 40, 70, 55]
}

df = pd.DataFrame(data)
print("sample data")
print(df)
# selecting specific clms
print("selecting specific clms")
print(df["Sales"])  # selecting single clm

# selecting multiple clms
print("selecting multiple clms")
print(df[["Sales", "Profit"]])  # selecting multiple clms


# filter rows based on conditions
print("filter rows based on conditions")    
print(df[df["Sales"] > 200])  # filter rows where sales is greater than 200

# filter rows based on multiple conditions
print("filter rows based on multiple conditions")
print(df[(df["Sales"] > 200) & (df["Profit"] > 50)])  # filter rows where sales is greater than 200 and profit is greater than 50

# filter using or
filter_or = df[(df["Sales"] > 200) | (df["Profit"]>50)]
print("filter using or")
print(filter_or)