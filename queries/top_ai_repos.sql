-- Top AI/ML repos ranked by popularity score
SELECT name, stars, forks, language, popularity_score
FROM github_repos
WHERE domain = 'AI/ML'
ORDER BY popularity_score DESC
LIMIT 10;