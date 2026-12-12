
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT / "data" / "silver" /
    "github" / "repositories.parquet"
)

df = pd.read_parquet(FILE_PATH)


checks = {
    "Exactly 100 records": len(df) == 100,
    "No missing repository IDs": df["repository_id"].notna().all(),
    "No missing repository names": df["full_name"].notna().all(),
    "No duplicate repository IDs": df["repository_id"].is_unique,
    "No duplicate repository names": df["full_name"].is_unique,
    "No negative stars": (df["stars"].dropna() >= 0).all(),
    "No negative forks": (df["forks"].dropna() >= 0).all(),
    "No negative open issues": (df["open_issues"].dropna() >= 0).all(),
    "Topic counts are consistent": (
        df["topic_count"] == df["topics"].apply(len)
    ).all()
}

print("     GITHUB DATA VALIDATION")


for check_name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{status}: {check_name}")


if all(checks.values()):
    print("\nAll quality checks passed!")
else:
    print("\nSome quality checks failed.")
    raise ValueError("Data quality validation failed.")
