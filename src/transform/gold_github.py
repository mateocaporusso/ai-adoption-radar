
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "silver" /
    "github" / "repositories.parquet"
)

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "gold" /
    "github"
)

OUTPUT_FILE = OUTPUT_DIR / "repository_metrics_by_language.parquet"


df = pd.read_parquet(INPUT_FILE)


df["language"] = df["language"].fillna("Unknown")

summary = (
    df.groupby("language")
    .agg(
        total_repositories=("repository_id", "count"),
        total_stars=("stars", "sum"),
        avg_stars=("stars", "mean"),
        total_forks=("forks", "sum"),
        avg_forks=("forks", "mean")
    )
    .reset_index()
)

summary = summary.sort_values(
    "total_stars",
    ascending=False
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

summary.to_parquet(OUTPUT_FILE, index=False)

print("       GITHUB GOLD TRANSFORM")


print(summary.to_string(index=False))

print(f"\nOutput file: {OUTPUT_FILE}")
print("\nGold transformation completed!")
