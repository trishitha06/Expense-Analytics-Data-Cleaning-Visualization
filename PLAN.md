# Expense Analytics – Implementation Plan

## 1. Input
A fictional CSV file containing 12 expense records with:
- Transaction ID
- Expense category
- Expense amount

The dataset will contain one missing amount, one accidentally duplicated transaction ID, and two different transactions with the same amount.

## 2. Expected Output
- Cleaned expense CSV file (clean.csv)
- Category-wise expense totals
- Labeled bar chart (category_totals.png)
- Test report containing actual test results
- README with execution instructions

## 3. Order of Operations
1. Create and inspect the raw expense CSV.
2. Read the CSV using Pandas.
3. Check the number of rows and missing values.
4. Convert the amount column into numeric format.
5. Identify and remove the documented duplicate transaction.
6. Replace the missing amount using the selected imputation policy.
7. Save the cleaned dataset.
8. Calculate category-wise totals using groupby.
9. Generate and save the bar chart using Matplotlib.
10. Perform normal and boundary-case testing.

## 4. Missing Value Policy
Replace the missing amount with the median of the available expense amounts. This is a simple imputation method that reduces the influence of unusually high or low expenses.

Imputed values are estimates and must not be treated as verified accounting values.

## 5. Dependencies
- Python
- Pandas
- NumPy
- Matplotlib

## 6. Reproducibility
The project will preserve the original CSV and use a Python script to generate the cleaned CSV, category totals and chart.