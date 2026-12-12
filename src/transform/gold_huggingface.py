
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "silver" /
    "huggingface" / "models.parquet"
)

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "gold" /
    "huggingface"
)

OUTPUT_FILE = OUTPUT_DIR / "model_metrics_by_task.parquet"

df = pd.read_parquet(INPUT_FILE)

df["pipeline_tag"] = df["pipeline_tag"].fillna("unknown")

summary = (
    df.groupby("pipeline_tag")
    .agg(
        total_models=("model_id", "count"),
        total_downloads=("downloads", "sum"),
        avg_downloads=("downloads", "mean"),
        avg_likes=("likes", "mean")
    )
    .reset_index()
)

summary = summary.sort_values(
    "total_downloads",
    ascending=False
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

summary.to_parquet(OUTPUT_FILE, index=False)

print("   HUGGING FACE GOLD TRANSFORM")

print(summary.to_string(index=False))

print(f"\nOutput file: {OUTPUT_FILE}")
print("\nGold transformation completed!")
