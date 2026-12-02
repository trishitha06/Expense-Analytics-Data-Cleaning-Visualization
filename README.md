# Expense Analytics – Data Cleaning and Visualization

## 1. Project Overview

The Expense Analytics project focuses on cleaning and analyzing a small fictional expense dataset belonging to a college club.

The project uses Python to identify duplicate transactions, handle missing expense amounts, calculate category-wise totals and visualize the results using a bar chart.

The main objective is to demonstrate basic data cleaning, data analysis, error handling and data visualization techniques.

## 2. Project Objectives

- Create a fictional expense dataset containing at least 12 records.
- Identify missing expense amounts.
- Detect and remove accidental duplicate transactions.
- Convert expense amounts into numeric format.
- Handle missing amounts using median imputation.
- Calculate total expenses for each category.
- Generate a labeled bar chart.
- Test the program using normal and boundary-case inputs.

## 3. Dataset Description

The original dataset is stored in `expenses_raw.csv`.

It contains three columns:

| Column | Description |
|---|---|
| Transaction_ID | Unique identifier assigned to an expense |
| Category | Expense category |
| Amount | Expense amount in Indian Rupees |

The original dataset contains 12 fictional expense records across three categories:

- Food
- Travel
- Stationery

### Data Issues Included

1. One missing expense amount.
2. One accidentally duplicated transaction ID (T005).
3. Two different transaction IDs with the same amount.

The original CSV is preserved to maintain data provenance and allow comparison with the cleaned dataset.

## 4. Data Cleaning Methodology

The following operations were performed using Pandas:

### 4.1 Numeric Conversion

The Amount column was converted into numeric format using `pd.to_numeric()`.

### 4.2 Duplicate Removal

Duplicate transactions were identified using Transaction_ID.

The first occurrence was retained, and the second occurrence of T005 was removed.

Different transaction IDs with identical amounts were preserved because they represent valid separate transactions.

### 4.3 Missing Value Handling

The missing amount was replaced using median imputation.

After removing the accidental duplicate, the available amounts were:

150, 150, 200, 250, 300, 300, 350, 450, 500, 500, 600

The median was ₹300.

Therefore, the missing amount for T004 was replaced with ₹300.

**Note:** An imputed amount is an estimate and must not be treated as a verified accounting value.

## 5. Category-wise Expense Analysis

Pandas `groupby()` and `sum()` were used to calculate total expenses by category.

| Category | Total Expense |
|---|---:|
| Food | ₹1,125 |
| Travel | ₹2,050 |
| Stationery | ₹600 |
| **Overall Total** | **₹3,775** |

The Food category total was independently calculated manually and compared with the program output. Both values were ₹1,125.

## 6. Data Visualization

Matplotlib was used to generate a bar chart representing category-wise expenses.

The chart includes:
- A descriptive title.
- Expense categories on the X-axis.
- Total expense in rupees on the Y-axis.
- Values displayed above each bar.
- Grid lines for easier comparison.

The chart is saved as `category_totals.png`.

### Observation

Travel has the highest expenditure of ₹2,050, while Stationery has the lowest expenditure of ₹600.

## 7. Testing and Validation

Four test cases were performed.

| Test ID | Test Description | Expected Behaviour |
|---|---|---|
| TC01 | Normal expense dataset | Clean successfully |
| TC02 | Empty expense table | Display an empty-data error |
| TC03 | All amounts missing | Display an all-missing error |
| TC04 | Unexpected category | Preserve and calculate the new category |

The actual results are recorded in `test_report.csv`.

The test script evaluates the results using assertions and error-message checks instead of assuming that all tests pass.

## 8. Actual Execution Results

The normal dataset contained 12 rows and 3 columns.

After cleaning:
- Cleaned rows: 11
- Rows removed: 1
- Missing amounts after cleaning: 0
- Duplicate transaction IDs remaining: 0
- Imputed amount for T004: ₹300

Category totals:
- Food: ₹1,125
- Travel: ₹2,050
- Stationery: ₹600
- Overall expense: ₹3,775

The four test cases should be reported using the actual results in `test_report.csv`.

## 9. Technologies and Dependencies

The project was developed using Python.

Required libraries:

| Library | Purpose |
|---|---|
| Pandas | Data manipulation and analysis |
| NumPy | Numeric operations and missing values |
| Matplotlib | Data visualization |

Python standard-library modules are not required for this project.

## 10. Environment Setup

### Prerequisites

- Python 3 installed.
- Visual Studio Code or another Python editor.
- Terminal or command prompt.

### Install Dependencies

Open the terminal in the project directory and execute:

```bash
python -m pip install pandas numpy matplotlib
```

### Verify Installation

```bash
python -c "import pandas, numpy, matplotlib; print('Setup successful')"
```

## 11. Execution Instructions

Run the Python files in the following order from the project directory:

### Step 1: Create the raw dataset

```bash
python create_dataset.py
```

Generates `expenses_raw.csv`.

### Step 2: Inspect the dataset

```bash
python inspect_data.py
```

Displays row counts, column types, missing values and duplicate IDs.

### Step 3: Clean the dataset

```bash
python clean_expenses.py
```

Generates `clean.csv`.

### Step 4: Calculate category totals

```bash
python category_analysis.py
```

Generates `category_summary.csv`.

### Step 5: Generate the chart

```bash
python visualize_expenses.py
```

Generates `category_totals.png`.

### Step 6: Execute tests

```bash
python test_expenses.py
```

Generates `test_report.csv`.

## 12. Project File Structure

```text
Expense_Analytics/
│
├── create_dataset.py
├── inspect_data.py
├── clean_expenses.py
├── category_analysis.py
├── visualize_expenses.py
├── test_expenses.py
│
├── expenses_raw.csv
├── clean.csv
├── category_summary.csv
├── category_totals.png
├── test_report.csv
│
├── PLAN.md
├── README.md
│
└── evidence/
    ├── 01_raw_dataset.png
    ├── 02_data_inspection.png
    ├── 03_data_cleaning.png
    ├── 04_category_analysis.png
    ├── 05_category_chart.png
    └── 06_testing_results.png
```

## 13. Limitations

1. The dataset contains only 12 fictional expense records, so the results may not represent actual college club spending.
2. Median imputation estimates missing amounts and may not reflect the real expense.
3. Duplicate detection relies on Transaction_ID. Incorrect or reused IDs could cause valid transactions to be removed.
4. The program uses a predefined list of expected categories for warning purposes. New categories are retained but require manual review.
5. The analysis only calculates category-wise totals and does not include monthly trends, budgets or tax calculations.

## 14. Data Provenance

All expense records were created artificially for this academic practical.

No real financial or personal transaction data was used.

The original dataset is preserved separately from the cleaned dataset.

## 15. Conclusion

The Expense Analytics project successfully demonstrates data cleaning, missing-value handling, duplicate detection, category-wise analysis and visualization using Python.

Pandas was used to process and analyze the expense records, while Matplotlib was used to present the results in a bar chart.

The project also includes validation tests to check normal and unusual input conditions. The generated CSV files, chart and test report provide evidence of the implementation.