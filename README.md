# Mutual Fund Analytics

This project is part of my Data Analyst internship at Bluestock.
The objective is to analyse mutual fund data and understand how
different schemes, fund houses and investment categories perform.

The first phase focuses on collecting data, understanding its
structure and identifying inconsistencies before further analysis.

## Day 1 – Project Setup and Data Ingestion

- Loaded and inspected 10 CSV datasets using Pandas.
- Checked data types, missing values and duplicate records.
- Retrieved NAV history for six scheme codes using MFAPI.
- Explored fund houses, categories, sub-categories and risk grades.
- Validated AMFI codes between fund master and NAV history.
- Documented data quality observations.

## Technologies Used

- Python 3.12
- Pandas
- NumPy
- Requests
- Git and GitHub

Additional dependencies are listed in requirements.txt.

## Project Structure

```text
mutual-fund-analytics/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── data_ingestion.py
│   └── live_nav_fetch.py
├── sql/
├── dashboard/
├── reports/
│   └── data_quality_summary.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset Overview

| Dataset | Records |
|---|---:|
| Fund Master | 40 |
| NAV History | 46,000 |
| AUM by Fund House | 90 |
| Monthly SIP Inflows | 48 |
| Category Inflows | 144 |
| Industry Folio Count | 21 |
| Scheme Performance | 40 |
| Investor Transactions | 32,778 |
| Portfolio Holdings | 322 |
| Benchmark Indices | 8,050 |
| **Total** | **87,533** |

## Initial Observations

No exact duplicate records were found across the supplied datasets.
The monthly SIP inflows dataset contained 12 missing values.

All 40 AMFI codes in the fund master were present in the NAV
history dataset.

During API integration, five of the six assigned scheme codes
returned different scheme names from those mentioned in the
assignment. These discrepancies have been documented for further
verification.

## How to Run

Create and activate a virtual environment using PowerShell.

```powershell
py -3.12 -m venv .venv-win
.\.venv-win\Scripts\Activate.ps1
```

Install the dependencies.

```powershell
python -m pip install -r requirements.txt
```

Place the 10 supplied CSV datasets in the data/raw directory.

Run the data ingestion script.

```powershell
python src/data_ingestion.py
```

Fetch NAV data from MFAPI.

```powershell
python src/live_nav_fetch.py
```

## Data Sources

- CSV datasets provided as part of the Bluestock internship.
- [MFAPI](https://www.mfapi.in/) for NAV data.

The supplied datasets and generated NAV files are excluded from
version control. The original datasets are required to reproduce
the local analysis.

## Documentation

[Day 1 Data Quality Summary](reports/data_quality_summary.md)

## Author

Garv Dhingra  
Data Analyst Intern | Bluestock