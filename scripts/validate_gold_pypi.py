
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT / "data" / "gold" /
    "pypi" / "package_metrics.parquet"
)

df = pd.read_parquet(FILE_PATH)

checks = {
    "Exactly 5 packages": len(df) == 5,
    "No missing package names": df["package"].notna().all(),
    "No duplicate packages": df["package"].is_unique,
    "No negative total downloads": (
        (df["total_downloads"] >= 0).all()
    ),
    "No negative average downloads": (
        (df["avg_daily_downloads"] >= 0).all()
    ),
    "No negative maximum downloads": (
        (df["max_daily_downloads"] >= 0).all()
    ),
    "Exactly 181 observed days per package": (
        (df["days_observed"] == 181).all()
    ),
    "First date is before last date": (
        (df["first_date"] <= df["last_date"]).all()
    )
}

print("PYPI GOLD DATA VALIDATION")

for check_name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{status}: {check_name}")

if all(checks.values()):
    print("\nAll Gold quality checks passed!")
else:
    print("\nSome quality checks failed.")
    raise ValueError("Gold data validation failed.")
