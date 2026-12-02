
import pandas as pd

# Step 1: Read the cleaned dataset
df = pd.read_csv("clean.csv")

print("========== CLEANED EXPENSE DATA ==========")
print(df)

# Step 2: Calculate category-wise totals using groupby
category_totals = df.groupby("Category")["Amount"].sum()

print("\n========== CATEGORY-WISE EXPENSE TOTALS ==========")
print(category_totals)

# Step 3: Calculate the overall expense
overall_total = df["Amount"].sum()

print("\nOverall Expense: Rs.", overall_total)

# Step 4: Convert the result into a DataFrame
summary = category_totals.reset_index()

# Rename the Amount column for clarity
summary = summary.rename(
    columns={"Amount": "Total_Expense"}
)

print("\n========== FINAL SUMMARY ==========")
print(summary)

# Step 5: Save the category summary
summary.to_csv("category_summary.csv", index=False)

print("\nCategory summary saved successfully!")
print("Output file: category_summary.csv")

# Step 6: Verify Food category total manually
food_total = df[df["Category"] == "Food"]["Amount"].sum()

print("\n========== MANUAL VERIFICATION ==========")
print("Food category total: Rs.", food_total)

expected_food_total = 1125

if food_total == expected_food_total:
    print("Verification successful!")
else:
    print("Verification failed!")

# Step 7: Verify overall total
if overall_total == 3775:
    print("Overall total verification successful!")
else:
    print("Overall total verification failed!")
