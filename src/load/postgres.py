
import os
from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]

GOLD_FILES = {
    "huggingface": ROOT_DIR / "data/gold/huggingface/model_metrics_by_task.parquet",
    "github": ROOT_DIR / "data/gold/github/repository_metrics_by_language.parquet",
    "pypi": ROOT_DIR / "data/gold/pypi/package_metrics.parquet",
}

EXPECTED_COLUMNS = {
    "huggingface": [
        "pipeline_tag",
        "total_models",
        "total_downloads",
        "avg_downloads",
        "avg_likes",
    ],
    "github": [
        "language",
        "total_repositories",
        "total_stars",
        "avg_stars",
        "total_forks",
        "avg_forks",
    ],
    "pypi": [
        "package",
        "total_downloads",
        "avg_daily_downloads",
        "max_daily_downloads",
        "min_daily_downloads",
        "days_observed",
        "first_date",
        "last_date",
    ],
}


def load_gold_data():
    datasets = {}

    for name, file_path in GOLD_FILES.items():
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        df = pd.read_parquet(file_path)

        if list(df.columns) != EXPECTED_COLUMNS[name]:
            raise ValueError(
                f"Unexpected columns in {name}: {list(df.columns)}"
            )

        if name == "pypi":
            for column in ["first_date", "last_date"]:
                df[column] = pd.to_datetime(df[column]).dt.date

        df = df.astype(object).where(pd.notna(df), None)

        datasets[name] = list(
            df.itertuples(index=False, name=None)
        )

        print(f"{name}: {len(datasets[name])} records prepared")

    return datasets


def load_sql_queries():
    sql_path = ROOT_DIR / "sql/queries/02_load_gold_data.sql"

    if not sql_path.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_path}")

    sql_text = sql_path.read_text(encoding="utf-8")

    queries = [
        statement.strip()
        for statement in sql_text.split(";")
        if statement.strip()
    ]

    if len(queries) != 3:
        raise ValueError(
            f"Expected 3 SQL statements, found {len(queries)}"
        )

    return queries


def main():
    import psycopg

    print("\nAI ADOPTION RADAR - POSTGRESQL LOAD\n")

    datasets = load_gold_data()
    queries = load_sql_queries()

    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise EnvironmentError(
            "Missing database variables: "
            + ", ".join(missing_variables)
        )

    connection_config = {
        "host": os.environ["DB_HOST"],
        "port": os.environ["DB_PORT"],
        "dbname": os.environ["DB_NAME"],
        "user": os.environ["DB_USER"],
        "password": os.environ["DB_PASSWORD"],
    }

    with psycopg.connect(**connection_config) as connection:
        with connection.cursor() as cursor:
            for query, dataset_name in zip(
                queries,
                ["huggingface", "github", "pypi"],
            ):
                rows = datasets[dataset_name]

                if rows:
                    cursor.executemany(query, rows)

                print(f"{dataset_name}: {len(rows)} records loaded")

    print("\nPostgreSQL load completed successfully!")


if __name__ == "__main__":
    main()
