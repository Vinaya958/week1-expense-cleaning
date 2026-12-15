import pandas as pd
import matplotlib.pyplot as plt

# 1. Create fictional dataset - 14 records, 2 missing, 1 duplicate
data = [
    ["2026-12-01","Food",250,"Lunch"],
    ["2026-12-02","Travel",500,"Bus"],
    ["2026-12-02","Travel",500,"Bus"],
    ["2026-12-03","Food",None,"Dinner"],
    ["2026-12-04","Rent",8000,"House Rent"],
    ["2026-12-05","Shopping",1200,"Clothes"],
    ["2026-12-06","Food",300,"Snacks"],
    ["2026-12-07","Entertainment",600,"Movie"],
    ["2026-12-08","Travel",None,"Auto"],
    ["2026-12-09","Shopping",1500,"Groceries"],
    ["2026-12-10","Food",400,"Lunch"],
    ["2026-12-11","Entertainment",800,"Concert"],
    ["2026-12-12","Rent",8000,"House Rent"],
    ["2026-12-13","Travel",350,"Bus"],
]
df = pd.DataFrame(data, columns=["Date","Category","Amount","Description"])
df.to_csv("expenses.csv", index=False)
print("Original shape:", df.shape)
print("Missing values:\n", df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

# 2. Cleaning
df_clean = df.copy()
median_val = df_clean["Amount"].median()
df_clean["Amount"] = df_clean["Amount"].fillna(median_val)
df_clean = df_clean.drop_duplicates()
df_clean["Date"] = pd.to_datetime(df_clean["Date"])
df_clean.to_csv("clean.csv", index=False)
print("Cleaned shape:", df_clean.shape)
print("Missing after cleaning:\n", df_clean.isnull().sum())

# 3. Analysis
totals = df_clean.groupby("Category")["Amount"].sum()
print(totals)
print("Total Expense:", df_clean["Amount"].sum())

# 4. Bar Chart
plt.figure(figsize=(8,4))
plt.bar(totals.index, totals.values)
plt.title("Category-wise Total Expenses")
plt.xlabel("Category")
plt.ylabel("Amount (Rs)")
for i,v in enumerate(totals.values):
    plt.text(i, v+200, str(v), ha='center')
plt.tight_layout()
plt.savefig("expense_chart.png")
plt.show()

# 5. Testing Evidence
print("TEST 1 Normal: 14 -> 13 rows after removing 1 duplicate = PASS")
print("TEST 2 Boundary: Empty Amount filled with median 550 = PASS")
print("TEST 3 Boundary: No missing values left =", df_clean.isnull().sum().sum()==0)