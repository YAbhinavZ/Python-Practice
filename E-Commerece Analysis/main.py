
import pandas as pd


# ==========================================
# 1. LOAD DATASET
# ==========================================

def load_data(file_path):
    df = pd.read_csv(
        file_path,
        index_col="Customer_id",
        low_memory=False
    )
    return df


# ==========================================
# 2. INITIAL DATA CLEANING
# ==========================================

def clean_numeric_columns(df):
    """Clean and convert selected columns into numeric format."""

    for col in ["Quantity", "Discount"]:
        df[col] = pd.to_numeric(
            df[col]
            .astype("string")
            .str.replace("%", "", regex=False)
            .str.strip(),
            errors="coerce"
        )

    return df


def convert_date_columns(df):
    """Convert date columns into datetime format."""

    date_cols = ["Order_date", "ShippingDate", "Delivered_date"]

    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


# ==========================================
# 3. HANDLE MISSING VALUES
# ==========================================

def handle_missing_values(df):
    """Fill numerical missing values using median
    and categorical missing values using mode.
    """

    # Numerical columns
    num_cols = df.select_dtypes(include="number").columns

    for col in num_cols:
        median_value = df[col].median()

        if pd.notna(median_value):
            df[col] = df[col].fillna(median_value)

    # Categorical columns
    cat_cols = df.select_dtypes(include=["object", "string"]).columns

    for col in cat_cols:
        mode_values = df[col].mode()

        if not mode_values.empty:
            df[col] = df[col].fillna(mode_values[0])

    return df


# ==========================================
# 4. DATASET SUMMARY
# ==========================================

def dataset_summary(df):
    print("\n========== DATASET SUMMARY ==========")

    print("Dataset Shape:", df.shape)

    print("\nMissing Values:")
    print(df.isnull().sum()[df.isnull().sum() > 0])

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)


# ==========================================
# 5. MAIN EXECUTION
# ==========================================

def main():

    file_path = "data/E-commerce_dataset_Kaggle.csv"

    # Load dataset
    df = load_data(file_path)

    # Clean data
    df = clean_numeric_columns(df)
    df = convert_date_columns(df)
    df = handle_missing_values(df)

    # Display summary
    dataset_summary(df)

    # Save cleaned dataset
    df.to_csv("data/cleaned_ecommerce.csv")

    print("\nCleaned dataset saved successfully!")


if __name__ == "__main__":
    main()
