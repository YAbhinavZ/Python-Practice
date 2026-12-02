import pandas as pd

df = pd.read_csv("data/E-commerce_dataset_Kaggle.csv",index_col=["Customer_id"])


# Display the first 5 rows.
# print(df.head())

# Find the number of rows and columns.
# print(df.shape)

# Check column names
# print(df.columns)

# Check data types.
# print(df.dtypes)

# Find missing values in each column.
# print(df.isnull().sum())


# Missing values percentage
# print((df.isnull().sum() / len(df)) * 100)

# Check for duplicate rows.
# print(df.duplicated().sum())

# print(df.describe())

# for col in df.select_dtypes(include="object").columns:
#     print(col, df[col].nunique())

date_cols = ["Order_date", "ShippingDate", "Delivered_date"]

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# print(df[date_cols].dtypes)
print(df)