import pandas as pd

# df = pd.read_csv("data.csv")
# df = pd.read_json("airports.json")
# print(df)
# df = pd.read_csv("matches.csv",index_col="id")

# Selection By Column  --

# print(df)
# print(df["city"].to_string())
# print(df[["Season","umpire1"]].to_string())


# Selection By Row/s
df = pd.read_csv("matches.csv",index_col="city")
# print(df.iloc[0])
# print(df.loc[3:10,["city","team1","team2"]])

cityName = input("Enter a city name - ")

try:
    print(df.loc[cityName])
except KeyError:
    print(f"{cityName} doesn't exists")

