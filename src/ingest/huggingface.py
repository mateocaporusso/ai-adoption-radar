
import json
from pathlib import Path

import requests


PROJECT_ROOT = Path(__file__).resolve().parents[2]


CONFIG_PATH = PROJECT_ROOT / "config" / "sources.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = json.load(file)

huggingface_config = config["huggingface"]


response = requests.get(
    huggingface_config["base_url"],
    params=huggingface_config["params"],
    timeout=30
)

response.raise_for_status()

models = response.json()


output_dir = PROJECT_ROOT / "data" / "bronze" / "huggingface"
output_dir.mkdir(parents=True, exist_ok=True)


output_file = output_dir / "models.json"

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(models, file, ensure_ascii=False, indent=2)


print("   HUGGING FACE DATA INGESTION")

print(f"Models collected: {len(models)}")
print(f"Output file: {output_file}")

print("\nIngestion completed successfully!")
