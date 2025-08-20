import psycopg2
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database credentials from your .env file
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")

def create_table_from_sql():
    """Connects to the database and runs the schema.sql file."""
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
        
        # Read the SQL file
        with open("./sql/schema.sql", 'r') as f:
            sql_query = f.read()
            
        # Execute the query
        cur.execute(sql_query)
        conn.commit()
        
        print("Database table 'orders_data' created successfully.")
        
    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error while creating table: {error}")
    finally:
        if conn is not None:
            conn.close()

if __name__ == "__main__":
    create_table_from_sql()
    