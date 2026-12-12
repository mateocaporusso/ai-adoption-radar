CREATE TABLE IF NOT EXISTS huggingface_metrics (
    pipeline_tag VARCHAR(100) PRIMARY KEY,
    total_models INTEGER NOT NULL,
    total_downloads BIGINT NOT NULL,
    avg_downloads NUMERIC(18, 2),
    avg_likes NUMERIC(18, 2)
);



CREATE TABLE IF NOT EXISTS github_metrics (
    language VARCHAR(100) PRIMARY KEY,
    total_repositories INTEGER NOT NULL,
    total_stars BIGINT NOT NULL,
    avg_stars NUMERIC(18, 2),
    total_forks BIGINT NOT NULL,
    avg_forks NUMERIC(18, 2)
);




CREATE TABLE IF NOT EXISTS pypi_metrics (
    package VARCHAR(100) PRIMARY KEY,
    total_downloads BIGINT NOT NULL,
    avg_daily_downloads NUMERIC(18, 2),
    max_daily_downloads BIGINT,
    min_daily_downloads BIGINT,
    days_observed INTEGER NOT NULL,
    first_date DATE,
    last_date DATE
);
