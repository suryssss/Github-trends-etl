#saving into postgresql

#imports
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

#get engine function 
def get_engine():
    DB_USER=os.getenv("DB_USER")
    DB_PASS=os.getenv("DB_PASS")
    DB_HOST=os.getenv("DB_HOST")
    DB_PORT=os.getenv("DB_PORT")
    DB_NAME=os.getenv("DB_NAME")

    
    connection_string=f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(connection_string)


def load_repositories(df):
    engine=get_engine()

    try:
        # Upsert: insert new repos, skip ones that already exist (by name)
        with engine.begin() as conn:
            inserted = 0
            skipped = 0
            for _, row in df.iterrows():
                result = conn.execute(text("""
                    INSERT INTO github_repos (name, stars, forks, language, description, created_at, domain, popularity_score, rank)
                    VALUES (:name, :stars, :forks, :language, :description, :created_at, :domain, :popularity_score, :rank)
                    ON CONFLICT (name) DO NOTHING
                """), row.to_dict())
                if result.rowcount > 0:
                    inserted += 1
                else:
                    skipped += 1
        print(f"[SUCCESS] github_repos - {inserted} inserted, {skipped} skipped (already exist)")
    except Exception as e:
        print(f"[ERROR] Failed to load into github_repos: {e}")
        raise

#function to save daily snapshot data into postgresql
def load_data(df):
    engine=get_engine()

    try:
        snapshot_df=df[["name","stars"]].copy()
        snapshot_df=snapshot_df.rename(columns={"name":"repo_name"})
        # Snapshots always append - one record per repo per day is expected
        snapshot_df.to_sql(
            "daily_snapshots",
            engine,
            if_exists="append",
            index=False
        )
        print(f"[SUCCESS] Loaded {len(snapshot_df)} rows into daily_snapshots")
    except Exception as e:
        print(f"[ERROR] Failed to load into daily_snapshots: {e}")
        raise

def load_to_postgres(df):
    load_repositories(df)
    load_data(df)
