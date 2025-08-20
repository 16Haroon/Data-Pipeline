import pandas as pd
import json
import os
from etl.config import RAW_DATA_PATH

def extract_data():
    """Extracts data from multiple raw sources (CSV and JSON)."""
    try:
        orders_df = pd.read_csv(os.path.join(RAW_DATA_PATH, "orders.csv"))
        
        with open(os.path.join(RAW_DATA_PATH, "customers.json"), 'r') as f:
            customers_data = json.load(f)
        customers_df = pd.DataFrame(customers_data)
        
        # combine the data for transformation
        combined_df = pd.merge(orders_df, customers_df, on='customer_id', how='left')
        
        return combined_df
    except Exception as e:
        print(f"Error during extraction: {e}")
        return None
    