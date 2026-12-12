
SELECT
    pipeline_tag,
    total_models,
    total_downloads,
    avg_downloads
FROM huggingface_metrics
ORDER BY total_downloads DESC
LIMIT 10;



SELECT
    language,
    total_repositories,
    total_stars,
    total_forks
FROM github_metrics
ORDER BY total_stars DESC
LIMIT 10;


SELECT
    package,
    total_downloads,
    avg_daily_downloads,
    observed_days
FROM pypi_metrics
ORDER BY total_downloads DESC;



SELECT
    package,
    avg_daily_downloads,
    max_daily_downloads,
    min_daily_downloads
FROM pypi_metrics
ORDER BY avg_daily_downloads DESC;



SELECT
    pipeline_tag,
    total_models,
    avg_likes
FROM huggingface_metrics
ORDER BY avg_likes DESC;
