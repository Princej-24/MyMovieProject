"""
Data Loader Module
Provides unified interfaces for reading raw, synthetic, processed, and SQLite database datasets.
"""

import os
import sqlite3
import pandas as pd
from typing import Optional

def load_processed_data(file_path: str = "data/processed/cleaned_movies.csv") -> pd.DataFrame:
    """Loads the main cleaned movie analytics dataset."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Processed dataset not found at {file_path}")
    df = pd.read_csv(file_path)
    return df

def load_raw_corrupted_data(file_path: str = "data/raw/raw_movies_with_errors.csv") -> pd.DataFrame:
    """Loads the raw corrupted dataset for demonstrating data cleaning."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Raw corrupted dataset not found at {file_path}")
    return pd.read_csv(file_path)

def load_public_benchmark_data(file_path: str = "data/raw/public_movies.csv") -> pd.DataFrame:
    """Loads verified public benchmark movies."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Public benchmark dataset not found at {file_path}")
    return pd.read_csv(file_path)

def load_from_sqlite(query: str, db_path: str = "database/sqlite/movie_analytics.db") -> pd.DataFrame:
    """Executes a SQL query against the SQLite database and returns a DataFrame."""
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database not found at {db_path}")
    conn = sqlite3.connect(db_path)
    try:
        df = pd.read_sql_query(query, conn)
        return df
    finally:
        conn.close()
