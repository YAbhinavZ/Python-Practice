import pandas as pd
df = pd.read_csv("matches.csv",index_col="id")
# Filtering  = Keeping the rows that match a condition
print(df.columns)
# Matches where team won by 1 wicket
teamWon = df[df["win_by_wickets"]==1]
teamWon2 = df[(df["win_by_wickets"]==1 )& (df["city"]=="Kolkata")]
teamWon3 = df[(df["city"]=="Kolkata" ) | (df["city"]=="Pune")]


print(teamWon3)

