
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "silver" /
    "pypi" / "downloads.parquet"
)

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "gold" /
    "pypi"
)

OUTPUT_FILE = OUTPUT_DIR / "package_metrics.parquet"

df = pd.read_parquet(INPUT_FILE)

summary = (
    df.groupby("package")
    .agg(
        total_downloads=("downloads", "sum"),
        avg_daily_downloads=("downloads", "mean"),
        max_daily_downloads=("downloads", "max"),
        min_daily_downloads=("downloads", "min"),
        days_observed=("date", "nunique"),
        first_date=("date", "min"),
        last_date=("date", "max")
    )
    .reset_index()
)

summary = summary.sort_values(
    "total_downloads",
    ascending=False
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

summary.to_parquet(OUTPUT_FILE, index=False)

print("PYPI GOLD TRANSFORM")
print(summary.to_string(index=False))
print(f"\nOutput file: {OUTPUT_FILE}")
print("\nGold transformation completed!")
