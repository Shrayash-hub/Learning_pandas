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
print(df)

#updating values using .loc[] method
# Syntex: df.loc[row_index,"clm_name"] = new_values

# increasing salary by normal clm accesing
df['salary'] = df['salary'] * 1.05
print(df)

