import schedule
import time
from extract import extract_github_data
from transform import transform_data
from load import load_to_postgres

def run_pipeline():
    print("--- Pipeline Started ---")

    # 1. Extract
    raw = extract_github_data()
    
    # 2. Transform
    clean = transform_data(raw)
    print(f"Processed {len(clean)} repositories")

    # 3. Load
    load_to_postgres(clean)
    
    print("--- Pipeline Finished ---")

# Run immediately once
run_pipeline()

# Schedule daily run
schedule.every().day.at("09:00").do(run_pipeline)

print("Waiting for next scheduled run at 09:00 AM... (Press Ctrl+C to stop)")

while True:
    schedule.run_pending()
    time.sleep(1)