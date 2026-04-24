# GitHub Trending Repositories ETL Pipeline

An automated ETL pipeline that ingests GitHub trending repository
data daily, transforms it using Python and Pandas, and loads it
into a normalized PostgreSQL database for trend analysis.

## Pipeline Architecture

GitHub API → Extract (Python) → Transform (Pandas) → Load (PostgreSQL)

## Tech Stack

- Python, Pandas, SQLAlchemy, psycopg2
- PostgreSQL
- GitHub REST API
- python-dotenv, schedule

## Features

- Pulls 100 trending repositories daily
- Categorizes repos by domain (AI/ML, Web Dev, Data Science etc.)
- Calculates weighted popularity scores
- Tracks star growth over time via daily snapshots
- Automated daily scheduling

## Setup

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your credentials to `.env` (see `.env.example`)
4. Run schema: `psql -d github_etl -f schema.sql`
5. Start pipeline: `python main.py`

## Sample Queries

See the `/queries` folder for analysis queries including:

- Top Python repositories by stars
- Fastest growing repos week-over-week
- Language popularity trends
- Top AI/ML repos
