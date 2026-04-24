-- Top 10 Python repositories by stars
SELECT name, stars, domain, popularity_score
FROM github_repos
WHERE language = 'Python'
ORDER BY stars DESC
LIMIT 10;