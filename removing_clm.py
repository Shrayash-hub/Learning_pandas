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

# we will use drop method to remove a clm from our dataframe
# Syntex: df.drop(columns = ["Colums_name"], inplace=False)
# inplace = False means it will return a new data , without changing original data
# inplace = True means it will do changes in original data only
df.drop(columns=["performance_score","Age"],inplace=True)
print(df)