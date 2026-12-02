
import pandas as pd

# Step 1: Read the original dataset
df = pd.read_csv("expenses_raw.csv")

print("========== BEFORE CLEANING ==========")
print(df)

# Record original information
original_rows = len(df)
original_missing = df["Amount"].isnull().sum()

print("\nOriginal row count:", original_rows)
print("Original missing amounts:", original_missing)

# Step 2: Convert Amount column into numeric format
df["Amount"] = pd.to_numeric(
    df["Amount"],
    errors="coerce"
)

print("\n========== AFTER NUMERIC CONVERSION ==========")
print("Amount data type:", df["Amount"].dtype)

# Step 3: Identify duplicate transaction IDs
duplicate_count = df["Transaction_ID"].duplicated().sum()

print("\nDuplicate transactions found:", duplicate_count)

# Remove only duplicate transaction IDs
# Keep the first occurrence
df = df.drop_duplicates(
    subset=["Transaction_ID"],
    keep="first"
)

print("Rows after duplicate removal:", len(df))

# Step 4: Handle missing amounts using median
missing_before = df["Amount"].isnull().sum()

if df["Amount"].notnull().sum() == 0:
    raise ValueError(
        "Cannot calculate median: all expense amounts are missing."
    )

median_amount = df["Amount"].median()

print("\nMedian expense amount:", median_amount)

df["Amount"] = df["Amount"].fillna(median_amount)

print("Missing amounts filled:", missing_before)

# Step 5: Verify cleaned dataset
print("\n========== CLEANED DATASET ==========")
print(df)

print("\n========== CLEANING SUMMARY ==========")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Rows removed:", original_rows - len(df))
print("Missing amounts before cleaning:", original_missing)
print("Missing amounts after cleaning:", df["Amount"].isnull().sum())
print("Duplicate IDs remaining:",
      df["Transaction_ID"].duplicated().sum())

# Step 6: Save cleaned dataset
df.to_csv("clean.csv", index=False)

print("\nCleaned dataset saved successfully as clean.csv")
