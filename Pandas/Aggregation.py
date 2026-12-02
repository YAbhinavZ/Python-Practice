import pandas as pd

#Aggregate : Reduce a set of values into a single summary value Used to summarize and analyzed often using groupby function
import pandas as pd

df = pd.read_csv("data2.csv", encoding="latin1")


# Whole dataframe

# print(df.mean(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))

# Single Column

# print(df["Year"].sum())
# print(df["Year"].mean())
# print(df["Year"].max())
# print(df["Year"].min())

group = df.groupby("Year")

print(group["Value"].mean())


