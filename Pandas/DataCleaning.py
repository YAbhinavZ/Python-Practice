import pandas as pd

# Data Cleaning - the process of fixing/removing incomplete,incorrect or irrelevant data
# ~ 75% of work done with pandas is data cleaning
df = pd.read_csv("matches.csv")


# 1 Drop irrelevant columns

df = df.drop(columns=["umpire1","umpire2","umpire3","venue"])


# 2 Handle missing data

# df = df.dropna(subset=["win_by_wickets"])
# df = df.fillna({"win_by_wickets":"None"})


# 3 Fix inconsistent values

# df["win_by_wickets"]= df["win_by_wickets"].replace({0: "Zero"})
# print(df)


# 4 Standarize Text

# df["city"] = df["city"].str.upper()
# print(df)

# 5 Fix data types

# df["win_by_runs"] = df["win_by_runs"].astype(bool)

# 6 Remove Duplicate values
df = df.drop_duplicates()

