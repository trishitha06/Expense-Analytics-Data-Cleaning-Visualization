
import pandas as pd

# Allowed original categories
ALLOWED_CATEGORIES = ["Food", "Travel", "Stationery"]


# ------------------------------------------------
# FUNCTION 1: Clean and validate expense data
# ------------------------------------------------

def clean_expenses(data):

    required_columns = [
        "Transaction_ID",
        "Category",
        "Amount"
    ]

    # Check required columns
    if not all(col in data.columns for col in required_columns):
        raise ValueError("Required columns are missing.")

    # Check empty dataset
    if data.empty:
        raise ValueError("Input expense table is empty.")

    # Work on a copy to preserve original input
    df = data[required_columns].copy()

    # Convert Amount into numeric format
    df["Amount"] = pd.to_numeric(
        df["Amount"],
        errors="coerce"
    )

    # Remove duplicate transaction IDs
    df = df.drop_duplicates(
        subset=["Transaction_ID"],
        keep="first"
    )

    # Check whether all amounts are missing
    if df["Amount"].notna().sum() == 0:
        raise ValueError(
            "All expense amounts are missing. "
            "Median imputation is not possible."
        )

    # Calculate median and fill missing values
    median_amount = df["Amount"].median()

    df["Amount"] = df["Amount"].fillna(median_amount)

    # Identify unexpected categories
    unexpected_categories = sorted(
        set(df["Category"].dropna()) -
        set(ALLOWED_CATEGORIES)
    )

    return df, unexpected_categories


# ------------------------------------------------
# FUNCTION 2: Record actual test results
# ------------------------------------------------

test_results = []


def record_result(case_id, input_description,
                  expected, actual, passed):

    test_results.append({
        "Case_ID": case_id,
        "Input": input_description,
        "Expected_Behavior": expected,
        "Actual_Behavior": actual,
        "Result": "PASS" if passed else "FAIL"
    })


# ------------------------------------------------
# TEST CASE 1: Normal expense dataset
# ------------------------------------------------

print("\n========== TEST CASE 1: NORMAL DATA ==========")

try:
    raw_data = pd.read_csv("expenses_raw.csv")

    cleaned, warnings = clean_expenses(raw_data)

    # Validate actual results
    assert len(cleaned) == 11
    assert cleaned["Amount"].isna().sum() == 0
    assert cleaned["Transaction_ID"].duplicated().sum() == 0

    food_total = cleaned.loc[
        cleaned["Category"] == "Food", "Amount"
    ].sum()

    assert food_total == 1125
    assert cleaned.loc[
        cleaned["Transaction_ID"] == "T004", "Amount"
    ].iloc[0] == 325

    actual = (
        f"Cleaned rows={len(cleaned)}, "
        f"missing amounts={cleaned['Amount'].isna().sum()}, "
        f"duplicate IDs={cleaned['Transaction_ID'].duplicated().sum()}, "
        f"Food total={food_total}"
    )

    record_result(
        "TC01",
        "Original 12-row expense CSV",
        "11 cleaned rows, no missing amounts or duplicate IDs, Food total Rs.1125",
        actual,
        True
    )

    print(actual)
    print("Result: PASS")

except Exception as e:

    record_result(
        "TC01",
        "Original 12-row expense CSV",
        "Clean successfully",
        str(e),
        False
    )

    print("Error:", e)
    print("Result: FAIL")


# ------------------------------------------------
# TEST CASE 2: Empty expense table
# ------------------------------------------------

print("\n========== TEST CASE 2: EMPTY TABLE ==========")

empty_data = pd.DataFrame(
    columns=["Transaction_ID", "Category", "Amount"]
)

try:
    cleaned, warnings = clean_expenses(empty_data)

    record_result(
        "TC02",
        "Empty expense table",
        "Display an empty-table error",
        "No error was generated.",
        False
    )

    print("Unexpected success: empty data was accepted.")
    print("Result: FAIL")

except ValueError as e:

    actual = str(e)

    passed = actual == "Input expense table is empty."

    record_result(
        "TC02",
        "Empty expense table",
        "Display an empty-table error",
        actual,
        passed
    )

    print("Actual message:", actual)
    print("Result:", "PASS" if passed else "FAIL")


# ------------------------------------------------
# TEST CASE 3: All amounts are missing
# ------------------------------------------------

print("\n========== TEST CASE 3: ALL MISSING AMOUNTS ==========")

missing_data = pd.DataFrame({
    "Transaction_ID": ["M001", "M002"],
    "Category": ["Food", "Travel"],
    "Amount": [None, None]
})

try:
    cleaned, warnings = clean_expenses(missing_data)

    record_result(
        "TC03",
        "Two records with all amounts missing",
        "Display an all-missing amount error",
        "No error was generated.",
        False
    )

    print("Unexpected success: all-missing data was accepted.")
    print("Result: FAIL")

except ValueError as e:

    actual = str(e)

    passed = (
        "All expense amounts are missing" in actual
    )

    record_result(
        "TC03",
        "Two records with all amounts missing",
        "Display an all-missing amount error",
        actual,
        passed
    )

    print("Actual message:", actual)
    print("Result:", "PASS" if passed else "FAIL")


# ------------------------------------------------
# TEST CASE 4: Unexpected category
# ------------------------------------------------

print("\n========== TEST CASE 4: UNEXPECTED CATEGORY ==========")

try:
    unexpected_data = raw_data.copy()

    # Add a new category with a unique transaction ID
    new_record = pd.DataFrame({
        "Transaction_ID": ["T012"],
        "Category": ["Miscellaneous"],
        "Amount": [75]
    })

    unexpected_data = pd.concat(
        [unexpected_data, new_record],
        ignore_index=True
    )

    cleaned, warnings = clean_expenses(unexpected_data)

    # Check that the new category is preserved
    assert "Miscellaneous" in cleaned["Category"].values

    miscellaneous_total = cleaned.loc[
        cleaned["Category"] == "Miscellaneous",
        "Amount"
    ].sum()

    assert miscellaneous_total == 75

    actual = (
        f"Miscellaneous category retained; "
        f"category total=Rs.{miscellaneous_total}; "
        f"warning categories={warnings}"
    )

    passed = "Miscellaneous" in warnings

    record_result(
        "TC04",
        "Original data plus T012 in Miscellaneous category",
        "Retain new category, calculate Rs.75 total and flag it for review",
        actual,
        passed
    )

    print(actual)
    print("Result:", "PASS" if passed else "FAIL")

except Exception as e:

    record_result(
        "TC04",
        "Original data plus T012 in Miscellaneous category",
        "Retain unexpected category and calculate its total",
        str(e),
        False
    )

    print("Error:", e)
    print("Result: FAIL")


# ------------------------------------------------
# SAVE THE TEST REPORT
# ------------------------------------------------

report = pd.DataFrame(test_results)

report.to_csv("test_report.csv", index=False)

print("\n========== FINAL TEST REPORT ==========")
print(report.to_string(index=False))

print("\nTotal test cases:", len(report))
print("Passed tests:", (report["Result"] == "PASS").sum())
print("Failed tests:", (report["Result"] == "FAIL").sum())

print("\nTest report saved as test_report.csv")
