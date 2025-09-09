# if we want to fill and estimated or contiguous value to the missing place then we can use in interpolation

# Imagine you have a set of points on a line, but one is missing. Interpolation is like drawing a line between the known points to make an intelligent guess about where the missing point should be

# It peserve data integrity
# smooth trends
# avoid data loss

# using interpolate() method

import pandas as pd

data = {
    "Time" : [1,2,3,4,5],
    "Value" : [10, None, 30, None, 50]
}

df = pd.DataFrame(data)
print("sample data")
print(df)

# syntex : df.interpolate(method="method_name", axis = 0, inplace= True)


# Method1 : linear
# linear (the default): This method treats the values as equally spaced. It's the "draw a straight line" method we used in the temperature example above

df["Value"] = df["Value"].interpolate(method = "linear")
print("After interpolation")
print(df)

# Method2: polynomila
# polynomial: This method fits a curve (a polynomial) to the known data points to estimate the missing ones. This can be more accurate if the data follows a curve rather than a straight line.

"""
when to use
1- time series data
2 - numeric data with trends
3 - avoiding dropping rows
"""

