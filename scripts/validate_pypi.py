
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT / "data" / "silver" /
    "pypi" / "downloads.parquet"
)

df = pd.read_parquet(FILE_PATH)

checks = {
    "Records exist": len(df) > 0,
    "No missing package names": df["package"].notna().all(),
    "No missing dates": df["date"].notna().all(),
    "No missing downloads": df["downloads"].notna().all(),
    "No negative downloads": (df["downloads"].dropna() >= 0).all(),
    "No duplicate package-date pairs": (
        ~df.duplicated(subset=["package", "date"])
    ).all(),
    "Exactly 5 packages": df["package"].nunique() == 5
}

print("PYPI DATA VALIDATION")

for check_name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{status}: {check_name}")

print("\nRecords by package:")
print(
    df.groupby("package")
    .size()
    .to_string()
)

if all(checks.values()):
    print("\nAll quality checks passed!")
else:
    print("\nSome quality checks failed.")
    raise ValueError("Data quality validation failed.")
