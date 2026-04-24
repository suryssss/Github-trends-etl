CREATE TABLE IF NOT EXISTS github_repos (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) UNIQUE,
    stars INT,
    forks INT,
    language VARCHAR(50),
    description TEXT,
    created_at DATE,
    domain VARCHAR(100),
    popularity_score FLOAT,
    rank FLOAT,
    ingested_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS daily_snapshots(
    id SERIAL PRIMARY KEY,
    repo_name VARCHAR(255),
    stars INT,
    snapshot_date DATE DEFAULT CURRENT_DATE
);