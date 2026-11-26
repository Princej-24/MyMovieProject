"""
Master Pipeline Orchestrator (src/main.py)
Executes the end-to-end Cinema Intelligence data pipeline:
Data Generation -> Cleaning & Validation -> EDA Charts -> SQLite Database Build.
"""

import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import logging
import pandas as pd

from src.data_cleaning import clean_movie_data
from src.data_validation import validate_dataset_schema, validate_data_quality
from src.eda import generate_all_eda_charts
from database.build_database import build_star_schema_database

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

def run_pipeline():
    logging.info("=== STARTING CINEMA INTELLIGENCE DATA PIPELINE ===")
    
    # 1. Check/Load Data
    raw_path = os.path.join("data", "raw", "raw_movies_with_errors.csv")
    if not os.path.exists(raw_path):
        logging.info("Generating raw and synthetic datasets...")
        import src.generate_data
    
    # 2. Clean Data
    logging.info(f"Loading corrupted raw data from {raw_path}...")
    df_raw = pd.read_csv(raw_path)
    logging.info(f"Raw dataset shape: {df_raw.shape}")
    
    df_cleaned, metrics = clean_movie_data(df_raw)
    logging.info(f"Cleaning complete. Metrics: {metrics}")
    
    # 3. Validate Data
    schema_res = validate_dataset_schema(df_cleaned)
    assert schema_res["valid"], f"Schema validation failed: {schema_res['missing_columns']}"
    
    quality_res = validate_data_quality(df_cleaned)
    assert quality_res["is_production_ready"], f"Quality validation failed: {quality_res}"
    logging.info("Data Validation PASSED: 100% Production Ready.")
    
    # Save Processed Datasets
    os.makedirs(os.path.join("data", "processed"), exist_ok=True)
    df_cleaned.to_csv(os.path.join("data", "processed", "cleaned_movies.csv"), index=False)
    df_cleaned.to_csv(os.path.join("data", "processed", "movie_analytics.csv"), index=False)
    logging.info("Processed datasets saved to data/processed/")
    
    # 4. Generate Visualizations (EDA)
    logging.info("Rendering EDA visualizations...")
    charts = generate_all_eda_charts(df_cleaned)
    logging.info(f"Generated {len(charts)} high-resolution charts in visualizations/")
    
    # 5. Build Relational Database
    logging.info("Building SQLite Star Schema database...")
    db_path = build_star_schema_database()
    logging.info(f"Database build complete at {db_path}")
    
    logging.info("=== PIPELINE EXECUTION COMPLETED SUCCESSFULLY! ===")

if __name__ == "__main__":
    run_pipeline()
