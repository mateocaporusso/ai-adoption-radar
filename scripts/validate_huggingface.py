from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT / "data" / "silver" /
    "huggingface" / "models.parquet"
)

df = pd.read_parquet(FILE_PATH)

checks = {
    "Exactly 100 records": len(df) == 100,
    "No missing model IDs": df["model_id"].notna().all(),
    "No duplicate model IDs": df["model_id"].is_unique,
    "No negative downloads": (df["downloads"].dropna() >= 0).all(),
    "No negative likes": (df["likes"].dropna() >= 0).all(),
}

print("   HUGGING FACE DATA VALIDATION")


for check_name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{status}: {check_name}")


if all(checks.values()):
    print("\nAll quality checks passed!")
else:
    print("\nSome quality checks failed.")
    raise ValueError("Data quality validation failed.")
