
import json
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "bronze" /
    "pypi" / "downloads.json"
)

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "silver" /
    "pypi"
)

OUTPUT_FILE = OUTPUT_DIR / "downloads.parquet"

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    packages_data = json.load(file)

records = []

for package_info in packages_data:

    package_name = package_info["package"]

    daily_records = package_info["data"]["data"]

    for record in daily_records:

        records.append({
            "package": package_name,
            "date": record.get("date"),
            "downloads": record.get("downloads"),
            "category": record.get("category")
        })

df = pd.DataFrame(records)

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

df["downloads"] = pd.to_numeric(
    df["downloads"],
    errors="coerce"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_parquet(OUTPUT_FILE, index=False)

print(" PYPI SILVER TRANSFORM")

print(f"Records processed: {len(df)}")
print(f"Packages: {df['package'].nunique()}")
print(f"Columns: {list(df.columns)}")

print("\nFirst 5 records:")
print(df.head().to_string(index=False))

print(f"\nOutput file: {OUTPUT_FILE}")
print("\nTransformation completed successfully!")
