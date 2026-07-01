import os
import pandas as pd
from google.cloud import bigquery
from datetime import datetime

# Note : set you google credetial environment variable before running
# os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "../credentials/your_key.json"

def execute_sovereign_ingestion():
    client = bigquery.Client()
    PROJECT_ID = "GCP_ID"
    DATASET_ID = "ledger_sovereignty_zone"
    TABLE_ID = f"{PROJECT_ID}.{DATASET_ID}.central_ledger_transactions"
    
    print("Reading raw data into memory...")
    df = pd.read_csv('../data/raw_sovereign_transactions.csv')
    initial_count = len(df)
    
    # DATA QUALITY & STANDARDIZATION LAYER 

    # Standardize text strings to prevent routing failures
    df['cadre_region'] = df['cadre_region'].astype(str).str.upper().str.strip()
    
    # Strict Quarantine: Drop critical nulls
    df_clean = df.dropna(subset=['transaction_id', 'account_id', 'cadre_region']).copy()
    
    # Temporal Validity Check: Quarantine future-dated transactions
    df_clean['timestamp'] = pd.to_datetime(df_clean['timestamp'])
    df_clean = df_clean[df_clean['timestamp'] <= datetime.utcnow()]
    
    quarantined_count = initial_count - len(df_clean)
    print(f"Data Quality Check Complete: Quarantined {quarantined_count} anomalous records.")
    
    # CLOUD ARCHITECTURE & UPLOAD

    # Create dataset if it doesn't exist
    client.create_dataset(f"{PROJECT_ID}.{DATASET_ID}", exists_ok=True)
    
    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_TRUNCATE", # Resets table for portfolio demonstration
        time_partitioning=bigquery.TimePartitioning(type_=bigquery.TimePartitioningType.DAY, field="timestamp"),
        clustering_fields=["cadre_region", "merchant_category"]
    )
    
    try:
        print(f"Streaming {len(df_clean)} records to BigQuery...")
        job = client.load_table_from_dataframe(df_clean, TABLE_ID, job_config=job_config)
        job.result() 
        print("Success: Data securely routed and stored in GCP.")
    except Exception as e:
        print(f"Pipeline Interrupted: {str(e)}")

#making sure that file only runs when called not by function calling
if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    execute_sovereign_ingestion()