"""
Power BI Datasets Exporter
Exports Star Schema dimension and fact tables to CSV format for Power BI Desktop ingestion.
"""

import os
import sqlite3
import pandas as pd

DB_PATH = os.path.join("database", "sqlite", "movie_analytics.db")
OUTPUT_DIR = os.path.join("powerbi", "datasets")

def export_powerbi_tables():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    
    tables = [
        "FACT_MOVIE_PERFORMANCE",
        "DIM_MOVIE",
        "DIM_DATE",
        "DIM_GENRE",
        "DIM_DIRECTOR",
        "DIM_PRODUCTION_COMPANY",
        "DIM_COUNTRY"
    ]
    
    for tbl in tables:
        df = pd.read_sql_query(f"SELECT * FROM {tbl}", conn)
        out_file = os.path.join(OUTPUT_DIR, f"{tbl.lower()}.csv")
        df.to_csv(out_file, index=False)
        print(f"Exported {tbl} ({len(df)} rows) -> {out_file}")
        
    conn.close()
    print("All Power BI datasets exported successfully.")

if __name__ == "__main__":
    export_powerbi_tables()
