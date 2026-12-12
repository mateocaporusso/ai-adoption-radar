from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

GOLD_FILE = (
    PROJECT_ROOT / "data" / "gold" /
    "huggingface" / "model_metrics_by_task.parquet"
)

SILVER_FILE = (
    PROJECT_ROOT / "data" / "silver" /
    "huggingface" / "models.parquet"
)

gold = pd.read_parquet(GOLD_FILE)
silver = pd.read_parquet(SILVER_FILE)

checks = {
    "Gold records exist": len(gold) > 0,
    "No missing pipeline categories": (
        gold["pipeline_tag"].notna().all()
    ),
    "No duplicate pipeline categories": (
        gold["pipeline_tag"].is_unique
    ),
    "No negative model counts": (
        (gold["total_models"] >= 0).all()
    ),
    "No negative total downloads": (
        (gold["total_downloads"] >= 0).all()
    ),
    "No negative average downloads": (
        (gold["avg_downloads"] >= 0).all()
    ),
    "Model counts reconcile with Silver": (
        gold["total_models"].sum() == len(silver)
    ),
    "Total downloads reconcile with Silver": (
        gold["total_downloads"].sum()
        == silver["downloads"].sum()
    )
}

print(" HUGGING FACE GOLD VALIDATION")

for name, result in checks.items():
    status = "PASS" if result else "FAIL"
    print(f"{status}: {name}")

if all(checks.values()):
    print("\nAll Gold quality checks passed!")
else:
    raise ValueError("Hugging Face Gold validation failed.")
