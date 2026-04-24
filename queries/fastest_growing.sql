-- Fastest growing repos in the last 7 days
SELECT 
    repo_name,
    MAX(stars) - MIN(stars) AS star_growth,
    MAX(stars) AS current_stars
FROM daily_snapshots
WHERE snapshot_date >= CURRENT_DATE - INTERVAL '7 days'
GROUP BY repo_name
ORDER BY star_growth DESC
LIMIT 10;