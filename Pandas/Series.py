import pandas as pd
# Series - A pandas ONE DIMENSIONAL Labelled Array that can hold any data type 
# Think of it like a single column in a spreadsheet
data = [100,102,104,101,2002]
series = pd.Series(data,index=["a","b","c","d","e"])

# print(series.loc["b"]) # To access series element using loc
series["c"] = 200
# print(series)

# print(series.iloc[0])

# Filter series element ----

print(series[series>=200])

# Series using dictionary
calories = {
    "Day 1" : 1759,
    "Day 2" : 2100,
    "Day 3" : 2400,
};

series = pd.Series(calories)


print(series)
print(series.loc["Day 3"])
print(series.iloc[0])