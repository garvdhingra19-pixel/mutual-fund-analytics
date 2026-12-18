# Data Quality Summary – Day 1

**Project:** Mutual Fund Analytics  
**Prepared by:** Garv Dhingra  
**Date:** 18 December 2026

## 1. Dataset Overview

A total of 10 CSV datasets containing 87,533 records were loaded
and inspected using Pandas. The fund master dataset contains
40 mutual fund schemes across 10 fund houses, covering 2 major
categories, 12 sub-categories and 5 risk grades.

## 2. Data Quality Checks

| Parameter | Result |
|---|---:|
| Datasets inspected | 10 |
| Total records | 87,533 |
| Duplicate rows | 0 |
| Missing values | 12 |
| Unique AMFI codes | 40 |
| Missing AMFI codes in NAV history | 0 |
| AMFI code coverage | 100% |
| Live NAV datasets fetched | 6 |

## 3. Key Observations

- No duplicate rows were found across the 10 datasets.

- The monthly SIP inflows dataset contains 12 missing values.
  These appear to be associated with the first year of YoY
  growth calculations, where previous-year data is unavailable.

- All 40 AMFI codes present in the fund master were also
  available in the NAV history dataset.

- Some date columns were imported as strings and will require
  conversion before performing time-series analysis.

- While fetching NAV data from MFAPI, five out of six scheme
  codes returned fund names different from those mentioned
  in the project assignment.

## 4. Scheme Mapping Discrepancies

| AMFI Code | Assigned Scheme | API Response |
|---|---|---|
| 125497 | HDFC Top 100 | SBI Small Cap |
| 119551 | SBI Bluechip | Aditya Birla Sun Life Banking & PSU Debt |
| 120503 | ICICI Bluechip | Axis ELSS Tax Saver |
| 118632 | Nippon Large Cap | Nippon India Large Cap |
| 119092 | Axis Bluechip | HDFC Money Market |
| 120841 | Kotak Bluechip | Quant Mid Cap |

## 5. Conclusion

The supplied datasets showed consistent AMFI code coverage
and no exact duplicate records. The main concern identified
during ingestion was the difference between the assigned
scheme names and the live API responses.

The original datasets have been retained without modification.
The scheme mappings should be verified before combining live
NAV data with the supplied historical records.