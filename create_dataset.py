
import pandas as pd
import numpy as np

# Step 1: Create fictional expense records
expenses = {
    "Transaction_ID": [
        "T001",
        "T002",
        "T003",
        "T004",
        "T005",
        "T006",
        "T007",
        "T008",
        "T009",
        "T010",
        "T011",
        "T005"  # Accidental duplicate transaction ID
    ],

    "Category": [
        "Food",
        "Travel",
        "Stationery",
        "Food",
        "Travel",
        "Stationery",
        "Food",
        "Travel",
        "Stationery",
        "Food",
        "Travel",
        "Stationery"
    ],

    "Amount": [
        250,
        500,
        150,
        np.nan,  # Missing amount
        500,     # Same amount as T002, but different ID
        300,
        200,
        450,
        150,     # Same amount as T003, but different ID
        350,
        600,
        300      # Duplicate transaction T005
    ]
}

# Step 2: Convert dictionary into DataFrame
df = pd.DataFrame(expenses)

# Step 3: Display the original dataset
print("ORIGINAL EXPENSE DATA")
print(df)

# Step 4: Display dataset information
print("\nDATASET INFORMATION")
print("Total rows:", len(df))
print("Missing values:", df["Amount"].isnull().sum())
print("Duplicate transaction IDs:",
      df["Transaction_ID"].duplicated().sum())

# Step 5: Save the dataset as CSV
df.to_csv("expenses_raw.csv", index=False)

print("\nRaw dataset saved successfully as expenses_raw.csv")
