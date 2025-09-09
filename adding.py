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

# adding a new clm
# syntex to add a new clm is df["new_clm_name"] = values

df["Bonus"] = df["salary"] * 0.1
print(df)


# Another method to insert an clm is using insert method
# Syntex : df.insert(location,"clm_name",data)

df.insert(0,"Employee_ID",[10,20,30,40,50,60,70,80])
print(df)