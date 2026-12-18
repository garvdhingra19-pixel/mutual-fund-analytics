import requests
import pandas as pd
from pathlib import Path

scheme_codes = [125497, 119551, 120503, 118632, 119092, 120841]

raw_folder = Path(__file__).resolve().parent.parent / "data" / "raw"

for code in scheme_codes:

    try:
        url = f"https://api.mfapi.in/mf/{code}"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        if not data.get("data"):
            print(code, "No NAV data available")
            continue

        meta = data["meta"]

        if str(meta["scheme_code"]) != str(code):
            print(code, "Unexpected scheme code returned")
            continue

        nav_df = pd.DataFrame(data["data"])

        nav_df["amfi_code"] = meta["scheme_code"]
        nav_df["scheme_name"] = meta["scheme_name"]

        nav_df.to_csv(raw_folder / f"nav_{code}.csv", index=False)

        print("\nScheme Code:", code)
        print("Scheme Name:", meta["scheme_name"])
        print("Total Records:", len(nav_df))
        print("CSV saved successfully")

    except (requests.RequestException, ValueError, KeyError, OSError) as error:
        print("Error for scheme:", code, error)