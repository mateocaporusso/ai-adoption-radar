INSERT INTO huggingface_metrics (
    pipeline_tag,
    total_models,
    total_downloads,
    avg_downloads,
    avg_likes
)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (pipeline_tag)
DO UPDATE SET
    total_models = EXCLUDED.total_models,
    total_downloads = EXCLUDED.total_downloads,
    avg_downloads = EXCLUDED.avg_downloads,
    avg_likes = EXCLUDED.avg_likes;



INSERT INTO github_metrics (
    language,
    total_repositories,
    total_stars,
    avg_stars,
    total_forks,
    avg_forks
)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (language)
DO UPDATE SET
    total_repositories = EXCLUDED.total_repositories,
    total_stars = EXCLUDED.total_stars,
    avg_stars = EXCLUDED.avg_stars,
    total_forks = EXCLUDED.total_forks,
    avg_forks = EXCLUDED.avg_forks;




INSERT INTO pypi_metrics (
    package,
    total_downloads,
    avg_daily_downloads,
    max_daily_downloads,
    min_daily_downloads,
    days_observed,
    first_date,
    last_date
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (package)
DO UPDATE SET
    total_downloads = EXCLUDED.total_downloads,
    avg_daily_downloads = EXCLUDED.avg_daily_downloads,
    max_daily_downloads = EXCLUDED.max_daily_downloads,
    min_daily_downloads = EXCLUDED.min_daily_downloads,
    days_observed = EXCLUDED.days_observed,
    first_date = EXCLUDED.first_date,
    last_date = EXCLUDED.last_date;
