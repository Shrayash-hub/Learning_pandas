import pandas as pd

data = {
    "Name": ['Ram', 'shyam', 'Mohan'],
    "Age": [23, 45, 56],
    "City": ['Delhi', 'Mumbai', 'Bangalore']
}

df = pd.DataFrame(data)
print(df)

# to convert a dataframe to a CSV file and if we dont want index column then use index=False
# df.to_csv("output.csv", index=False)

# to convert a dataframe to an Excel file 
df.to_excel("output.xlsx", index=False)

# to convert a dataframe to a JSON file 
# df.to_json("output.json", index=False) 