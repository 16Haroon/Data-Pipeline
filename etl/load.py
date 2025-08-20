import pandas as pd
import psycopg2
from io import StringIO
from etl.config import DB_HOST, DB_NAME, DB_USER, DB_PASSWORD, DB_PORT

def load_data(df: pd.DataFrame):
    """Loads a DataFrame into a PostgreSQL database table."""
    if df is None or df.empty:
        print("No data to load.")
        return

    conn = None
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )
        cur = conn.cursor()
        
        cur.execute("TRUNCATE TABLE orders_data RESTART IDENTITY;")
        
        buffer = StringIO()
        df.to_csv(buffer, index=False, header=False)
        buffer.seek(0)
        
        cur.copy_from(buffer, 'orders_data', sep=',', columns=df.columns)
        
        conn.commit()
        print(f"Successfully loaded {len(df)} rows into the 'orders_data' table.")
        
    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error while loading data: {error}")
    finally:
        if conn is not None:
            conn.close()
