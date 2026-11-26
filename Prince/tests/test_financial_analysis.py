"""
Test Suite: Financial Calculations and Edge Cases
Tests 11-13: Zero budget ROI calculation, revenue reconciliation, empty dataset.
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.data_cleaning import clean_movie_data
from src.financial_analysis import calculate_macro_financial_kpis

def test_zero_budget_roi_calculation():
    """Test 11: Division by zero is prevented when budget is zero or missing."""
    df_zero = pd.DataFrame([{
        "movie_id": "Z1", "movie_title": "Indie Film", "release_date": "2021-01-01",
        "release_year": 2021, "release_month": 1, "genre": "Drama", "country": "United States",
        "director": "Dir Z", "production_company": "Indie", "runtime": 90, "imdb_rating": 7.0,
        "vote_count": 100, "budget": 0, "domestic_revenue": 50000, "international_revenue": 50000,
        "worldwide_revenue": 100000, "currency": "USD", "profit": 100000, "roi_percentage": np.nan,
        "popularity": 40.0, "movie_status": "Released", "data_source": "Test"
    }])
    cleaned, _ = clean_movie_data(df_zero)
    # The cleaning pipeline imputes missing/zero budget or protects division
    assert cleaned.iloc[0]["budget"] > 0
    assert not np.isinf(cleaned.iloc[0]["roi_percentage"])

def test_revenue_reconciliation():
    """Test 12: Worldwide Revenue equals Domestic Revenue + International Revenue."""
    df_rec = pd.DataFrame([{
        "movie_id": "R1", "movie_title": "Mismatch Movie", "release_date": "2022-01-01",
        "release_year": 2022, "release_month": 1, "genre": "Action", "country": "United States",
        "director": "Dir R", "production_company": "Comp R", "runtime": 100, "imdb_rating": 7.0,
        "vote_count": 1000, "budget": 10000000, "domestic_revenue": 20000000, "international_revenue": 30000000,
        "worldwide_revenue": 99999999, # Intentional mismatch
        "currency": "USD", "profit": 89999999, "roi_percentage": 899.9,
        "popularity": 80.0, "movie_status": "Released", "data_source": "Test"
    }])
    cleaned, _ = clean_movie_data(df_rec)
    row = cleaned.iloc[0]
    assert row["worldwide_revenue"] == (row["domestic_revenue"] + row["international_revenue"])

def test_empty_dataset_handling():
    """Test 13: Empty dataset does not crash the cleaning pipeline."""
    df_empty = pd.DataFrame(columns=[
        "movie_id", "movie_title", "release_date", "release_year", "release_month",
        "genre", "country", "director", "production_company", "runtime", "imdb_rating",
        "vote_count", "budget", "domestic_revenue", "international_revenue",
        "worldwide_revenue", "currency", "profit", "roi_percentage", "popularity",
        "movie_status", "data_source"
    ])
    cleaned, metrics = clean_movie_data(df_empty)
    assert len(cleaned) == 0
    assert metrics["final_rows"] == 0
