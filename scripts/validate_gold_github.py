from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

GOLD_FILE = (
    PROJECT_ROOT / "data" / "gold" /
    "github" / "repository_metrics_by_language.parquet"
)

SILVER_FILE = (
    PROJECT_ROOT / "data" / "silver" /
    "github" / "repositories.parquet"
)

gold = pd.read_parquet(GOLD_FILE)
silver = pd.read_parquet(SILVER_FILE)

checks = {
    "Gold records exist": len(gold) > 0,
    "No missing language categories": (
        gold["language"].notna().all()
    ),
    "No duplicate language categories": (
        gold["language"].is_unique
    ),
    "No negative repository counts": (
        (gold["total_repositories"] >= 0).all()
    ),
    "No negative total stars": (
        (gold["total_stars"] >= 0).all()
    ),
    "No negative total forks": (
        (gold["total_forks"] >= 0).all()
    ),
    "Repository counts reconcile with Silver": (
        gold["total_repositories"].sum() == len(silver)
    ),
    "Total stars reconcile with Silver": (
        gold["total_stars"].sum() == silver["stars"].sum()
    ),
    "Total forks reconcile with Silver": (
        gold["total_forks"].sum() == silver["forks"].sum()
    )
}

print("      GITHUB GOLD VALIDATION")

for name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{status}: {name}")

if all(checks.values()):
    print("\nAll Gold quality checks passed!")
else:
    raise ValueError("GitHub Gold validation failed.")
