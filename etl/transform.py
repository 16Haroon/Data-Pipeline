import pandas as pd

def transform_data(df: pd.DataFrame):
    """Cleans and transforms the raw data."""
    if df is None:
        return None

    # handle missing values: Fill missing 'email' with a placeholder
    df['email'].fillna('unknown_email', inplace=True)
    
    # correct data types: Ensure 'order_date' is a proper datetime object
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # standardize column names
    df.columns = [col.lower().strip().replace(' ', '_') for col in df.columns]
    
    # calculate a new feature: 'order_value_usd'
    df['order_value_usd'] = df['quantity'] * df['unit_price']
    
    return df