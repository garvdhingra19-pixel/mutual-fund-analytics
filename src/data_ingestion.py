import pandas as pd
from pathlib import Path

raw_folder = Path(__file__).resolve().parent.parent / "data" / "raw"

csv_files = sorted(raw_folder.glob("[0-9][0-9]_*.csv"))

print("Total datasets:", len(csv_files))

datasets = {}

for file in csv_files:

    df = pd.read_csv(file)

    datasets[file.stem] = df

    print("\n" + "=" * 60)
    print("Dataset:", file.name)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())


summary = []

for name, df in datasets.items():

    summary.append({
        "Dataset": name,
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": df.isnull().sum().sum(),
        "Duplicates": df.duplicated().sum()
    })

summary_df = pd.DataFrame(summary)

print("\nData Quality Overview")
print(summary_df.to_string(index=False))

fund_master = datasets["01_fund_master"]

print("\nFund Master Columns:")
print(fund_master.columns.tolist())

fund_master = datasets["01_fund_master"]

print("\nUnique Fund Houses:")
print(fund_master["fund_house"].unique())

print("\nUnique Categories:")
print(fund_master["category"].unique())

print("\nUnique Sub-Categories:")
print(fund_master["sub_category"].unique())

print("\nUnique Risk Grades:")
print(fund_master["risk_category"].unique())

print("\nTotal Unique AMFI Codes:")
print(fund_master["amfi_code"].nunique())

nav_history = datasets["02_nav_history"]

master_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = master_codes - nav_codes

print("\nAMFI Code Validation")

print("Unique codes in Fund Master:", len(master_codes))
print("Unique codes in NAV History:", len(nav_codes))

print("Missing codes:", missing_codes)

if not missing_codes:
    print("All fund master codes exist in NAV history.")
else:
    print("Missing AMFI codes:", len(missing_codes))


    sip = datasets["04_monthly_sip_inflows"]

print("\nMonthly SIP Missing Values:")
print(sip.isnull().sum())

sip = datasets["04_monthly_sip_inflows"]

print("\nMonthly SIP Missing Values:")
print(sip.isnull().sum())

print("\nMonths With Missing Values:")
print(sip.loc[sip.isnull().any(axis=1), "month"])