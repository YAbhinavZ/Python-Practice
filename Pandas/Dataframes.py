import pandas as pd

data = {
    "Name": ["Abhinav","Aditya","Aman"],
    "Age" : [21,22,22],
    "Job" : ["SDE ","Editor", "Vibe Coder"]
}

df = pd.DataFrame(data,index=["Employee 1","Employee 2","Employee 3"])

# print(df.loc["Employee 2"])

# Add column
df["Hobby"] = ["Reading","Playing","Gaming"]
# print(df)

new_dataframe =pd.DataFrame( [{
    "Name": "Susant",
    "Age": 53,
    "Job" : "Developer",
    "Hobby": "Acting"
}],index=["Employee 4"])

df = pd.concat([df,new_dataframe])
print(df)


