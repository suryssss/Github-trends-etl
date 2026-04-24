-- Most popular languages by average popularity score
SELECT 
    language,
    COUNT(*) AS repo_count,
    ROUND(AVG(popularity_score)::numeric, 2) AS avg_score,
    SUM(stars) AS total_stars
FROM github_repos
WHERE language != 'Unknown'
GROUP BY language
ORDER BY avg_score DESC
LIMIT 10;