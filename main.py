import logging
from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def run_pipeline():
    """Executes the full ETL pipeline."""
    logging.info("Starting the E-Commerce data pipeline...")
    try:

        extracted_df = extract_data()
        
        cleaned_df = transform_data(extracted_df)
        
        load_data(cleaned_df)
        
        logging.info("Data pipeline completed successfully.")
        
    except Exception as e:
        logging.error(f"An error occurred during the pipeline execution: {e}")

if __name__ == "__main__":
    run_pipeline()
    # you can add automation here using APScheduler if you want.
    #  this will run the pipeline once.

