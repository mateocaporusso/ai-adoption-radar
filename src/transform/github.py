import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]



INPUT_FILE = (
    PROJECT_ROOT / "data" / "bronze" /
    "github" / "repositories.json"
)

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "silver" /
    "github"
)

OUTPUT_FILE = OUTPUT_DIR / "repositories.parquet"


with open(INPUT_FILE, "r", encoding="utf-8") as file:
    repositories = json.load(file)

records = []

for repo in repositories:
    records.append({
        "repository_id": repo.get("id"),
        "full_name": repo.get("full_name"),
        "description": repo.get("description"),
        "url": repo.get("html_url"),
        "stars": repo.get("stargazers_count"),
        "forks": repo.get("forks_count"),
        "open_issues": repo.get("open_issues_count"),
        "language": repo.get("language"),
        "created_at": repo.get("created_at"),
        "updated_at": repo.get("updated_at"),
        "pushed_at": repo.get("pushed_at"),
        "topics": repo.get("topics") or [],
        "is_fork": repo.get("fork"),
        "is_archived": repo.get("archived")
    })

df = pd.DataFrame(records)

df["stars"] = pd.to_numeric(df["stars"], errors="coerce")
df["forks"] = pd.to_numeric(df["forks"], errors="coerce")
df["open_issues"] = pd.to_numeric(
    df["open_issues"], errors="coerce"
)

for column in ["created_at", "updated_at", "pushed_at"]:
    df[column] = pd.to_datetime(
        df[column], errors="coerce", utc=True
    )

df["topic_count"] = df["topics"].apply(len)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_parquet(OUTPUT_FILE, index=False)

print("      GITHUB SILVER TRANSFORM")

print(f"Records processed: {len(df)}")
print(f"Columns: {list(df.columns)}")
print(f"Output file: {OUTPUT_FILE}")

print("\nTransformation completed successfully!")
