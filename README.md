# Week 1 - Expense Data Cleaning & EDA
## How to Run
1. Open in Google Colab
2. Run main.py
3. It creates expenses.csv, clean.csv, expense_chart.png

## Observations
- Original data: 14 records, 2 missing Amount values, 1 duplicate row
- Missing values filled with median (550)
- Duplicate removed, final data: 13 records
- Highest expense: Rent (Rs.16000)
- Total expense: Rs.23000

## Limitations
- Fictional small dataset, only 14 records
- Median filling may not suit real large data
- No income / date-wise trend analysis done

## Testing Evidence
- Normal case: 14 -> 13 rows after cleaning = PASS
- Boundary case: Missing Amount -> filled with 550 = PASS
- Boundary case: No missing values after cleaning = PASS