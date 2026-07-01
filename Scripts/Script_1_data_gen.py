import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# function to get the records 
def build_sovereign_dataset():
    print("Initializing generation of 1,000,000 regional transactions...")
    np.random.seed(101)
    total_records = 1000000
    
    # base identifiers
    transaction_ids = [f"TXN-{np.random.randint(100000, 999999)}" for _ in range(total_records)]
    account_ids = np.random.randint(50000, 60000, total_records)
    amounts = np.round(np.random.uniform(10.50, 50000.00, total_records), 2)
    
    # Administrative Cadre Routing Codes (The core governance metric)
    # where HR = Haryana, PB = Punjab, MH = Maharashtra, DL = Delhi
    cadres = ['HR', 'PB', 'MH', 'DL', '  hr  ', 'pb'] # Injected messy strings for cleaning
    cadre_regions = np.random.choice(cadres, total_records, p=[.25, .20, .30, .20, .03, .02])
    #Addig probabilty to get these

    merchant_categories = np.random.choice(['Retail', 'B2B Services', 'Travel', 'Software'], total_records)
    
    # 3. temporal data of Past 30 days
    start_date = datetime.utcnow() - timedelta(days=30)
    timestamps = [start_date + timedelta(minutes=int(m)) for m in np.random.randint(0, 43200, total_records)]
    
    df = pd.DataFrame({
        'transaction_id': transaction_ids,
        'account_id': account_ids,
        'amount': amounts,
        'currency': 'INR',
        'cadre_region': cadre_regions,
        'merchant_category': merchant_categories,
        'timestamp': timestamps
    })
    
    # injecting data quality anomalies to our test pipeline
    print("Injecting compliance anomalies (Future dates, Null IDs)...")
    
    # anomaly 1: future dates (Invalid for a ledger)
    future_indices = np.random.choice(total_records, size=500, replace=False)
    df.loc[future_indices, 'timestamp'] = datetime.utcnow() + timedelta(days=2)
    
    # anomaly 2: Missing account IDs
    null_indices = np.random.choice(total_records, size=150, replace=False)
    df.loc[null_indices, 'account_id'] = np.nan
    
    # saving locally
    os.makedirs('../data', exist_ok=True)
    df.to_csv('../data/raw_sovereign_transactions.csv', index=False)
    print("Success: Generated raw_sovereign_transactions.csv")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    build_sovereign_dataset()