import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "frank", "raj", "simran"],
    "Age": [24, 27, 22, 32, 29, 30, 28, 26],
    "salary": [50000, 60000, 55000, 70000, 65000, 62000, 58000, 59000],
    "performance_score": [3, 4, 5, 2, 4, 3, 5, 4]
}

df = pd.DataFrame(data)
print("sample data")
print(df)

# what describe() function does is it generates descriptive statistics that summarize the central tendency, dispersion and shape of a dataset’s distribution, excluding NaN values.
print("desciptive statistics")
print(df.describe())

# count is the number of non-null entries
# mean is the average value
# std is the standard deviation which measures the amount of variation or dispersion of a set of values    
# min is the minimum value
# 25% is the 25th percentile value means 25% of the data falls below this value - first quartile (Q1)
# 50% is the median or 50th percentile value means 50% of the data falls below this value
# 75% is the 75th percentile value means 75% of the data falls below this value - third quartile (Q3)
# max is the maximum value
# describe() function by default only analyzes numeric columns, but if you want to include all columns (including non-numeric ones), you can use the parameter include='all'
