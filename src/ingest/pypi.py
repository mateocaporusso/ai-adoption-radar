
import json
from pathlib import Path

import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]

CONFIG_PATH = PROJECT_ROOT / "config" / "sources.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as file:
    config = json.load(file)

pypi_config = config["pypi"]

packages_data = []

for package in pypi_config["packages"]:

    url = f"{pypi_config['base_url']}/{package}/overall"

    response = requests.get(
        url,
        params={"mirrors": "true"},
        timeout=30
    )

    response.raise_for_status()

    package_data = response.json()

    packages_data.append({
        "package": package,
        "data": package_data
    })

    print(f"Collected: {package}")

OUTPUT_DIR = (
    PROJECT_ROOT / "data" / "bronze" / "pypi"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "downloads.json"

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(
        packages_data,
        file,
        ensure_ascii=False,
        indent=2
    )

print("PYPI DATA INGESTION")


print(f"Packages collected: {len(packages_data)}")
print(f"Output file: {OUTPUT_FILE}")

print("\nPyPI ingestion completed successfully!")
