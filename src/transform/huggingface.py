import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]


INPUT_FILE = (
    PROJECT_ROOT / "data" / "bronze" /
    "huggingface" / "models.json"
)

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "silver" /
    "huggingface"
)

OUTPUT_FILE = OUTPUT_DIR / "models.parquet"


with open(INPUT_FILE, "r", encoding="utf-8") as file:
    models = json.load(file)

records = []

for model in models:
    records.append({
        "model_id": model.get("id") or model.get("modelId"),
        "likes": model.get("likes"),
        "downloads": model.get("downloads"),
        "is_private": model.get("private"),
        "pipeline_tag": model.get("pipeline_tag"),
        "library_name": model.get("library_name"),
        "created_at": model.get("createdAt"),
        "tags": model.get("tags") or []
    })


df = pd.DataFrame(records)


df["likes"] = pd.to_numeric(df["likes"], errors="coerce")
df["downloads"] = pd.to_numeric(df["downloads"], errors="coerce")

df["created_at"] = pd.to_datetime(
    df["created_at"],
    errors="coerce",
    utc=True
)

df["tag_count"] = df["tags"].apply(len)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_parquet(OUTPUT_FILE, index=False)

print("   HUGGING FACE SILVER TRANSFORM")


print(f"Records processed: {len(df)}")
print(f"Columns: {list(df.columns)}")
print(f"Output file: {OUTPUT_FILE}")

print("\nTransformation completed successfully!")
