import pandas as pd

data = {
    "Name": ["Alice", "None", "Charlie", "David", "Eva", "frank", "raj", "simran"],
    "Age": [24, None, 22, 32, 29, 30, 28, 26],
    "salary": [50000, None, 55000, 70000, 65000, 62000, 58000, 59000],
    "performance_score": [3, None, 5, 2, 4, 3, 5, 4],
    "Sales": [150, None, 300, 400, 180, 220, 330, 290],
    "Profit": [20, None, 80, 90, 30, 40, 70, 55]
}
df = pd.DataFrame(data)
print(df)
# if we want to find that , where the values are none
# unsing .isnull() function
print(df.isnull())

# if we want to get the count of number of values that are null in each clm
print(df.isnull().sum())

# if we want to drop the clm or rows where values are null
# using dropna() function

df.dropna(axis = 0, inplace = True) # drop rows with missing values
print(df)

# if we want to fill the values at the missing palces
# we can use fillna() function
# Syntex: .fillna(value,inplace = True)
df.fillna(0,inplace = True)

# filling mean value to the missing place
df["Age"].fillna(df["Age"].mean(),inplace= True)

print(df)






