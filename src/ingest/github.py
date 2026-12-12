
import json
from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]


CONFIG_PATH = PROJECT_ROOT / "config" / "sources.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = json.load(file)

github_config = config["github"]

response = requests.get(
    github_config["base_url"],
    params=github_config["params"],
    headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    },
    timeout=30
)

response.raise_for_status()

repositories = response.json()["items"]

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "bronze" / "github"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "repositories.json"

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(
        repositories,
        file,
        ensure_ascii=False,
        indent=2
    )

print("      GITHUB DATA INGESTION")

print(f"Repositories collected: {len(repositories)}")
print(f"Output file: {OUTPUT_FILE}")

print("\nGitHub ingestion completed successfully!")
