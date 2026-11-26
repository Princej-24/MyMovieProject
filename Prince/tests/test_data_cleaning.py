"""
Test Suite: Data Cleaning Pipeline
Tests 1-10: Missing budget, missing rating, duplicate movie ID, rating below 0,
rating above 10, negative budget, negative revenue, invalid date, invalid runtime, missing genre.
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.data_cleaning import clean_movie_data

@pytest.fixture
def sample_corrupted_df():
    data = [
        # Normal
        {"movie_id": "M1", "movie_title": "Film One", "release_date": "2020-01-01", "release_year": 2020, "release_month": 1, "genre": "Action", "country": "United States", "director": "Dir A", "production_company": "Comp A", "runtime": 120, "imdb_rating": 8.0, "vote_count": 5000, "budget": 10000000, "domestic_revenue": 15000000, "international_revenue": 20000000, "worldwide_revenue": 35000000, "currency": "USD", "profit": 25000000, "roi_percentage": 250.0, "popularity": 85.0, "movie_status": "Released", "data_source": "Test"},
        # Case 1: Missing budget
        {"movie_id": "M2", "movie_title": "Film Two", "release_date": "2020-02-01", "release_year": 2020, "release_month": 2, "genre": "Action", "country": "United States", "director": "Dir B", "production_company": "Comp B", "runtime": 110, "imdb_rating": 7.0, "vote_count": 2000, "budget": np.nan, "domestic_revenue": 5000000, "international_revenue": 5000000, "worldwide_revenue": 10000000, "currency": "USD", "profit": np.nan, "roi_percentage": np.nan, "popularity": 60.0, "movie_status": "Released", "data_source": "Test"},
        # Case 2: Missing rating
        {"movie_id": "M3", "movie_title": "Film Three", "release_date": "2020-03-01", "release_year": 2020, "release_month": 3, "genre": "Comedy", "country": "United Kingdom", "director": "Dir C", "production_company": "Comp C", "runtime": 95, "imdb_rating": np.nan, "vote_count": 1200, "budget": 5000000, "domestic_revenue": 6000000, "international_revenue": 4000000, "worldwide_revenue": 10000000, "currency": "USD", "profit": 5000000, "roi_percentage": 100.0, "popularity": 70.0, "movie_status": "Released", "data_source": "Test"},
        # Case 3: Duplicate ID (Duplicate of M1)
        {"movie_id": "M1", "movie_title": "Film One Dup", "release_date": "2020-01-01", "release_year": 2020, "release_month": 1, "genre": "Action", "country": "United States", "director": "Dir A", "production_company": "Comp A", "runtime": 120, "imdb_rating": 8.0, "vote_count": 5000, "budget": 10000000, "domestic_revenue": 15000000, "international_revenue": 20000000, "worldwide_revenue": 35000000, "currency": "USD", "profit": 25000000, "roi_percentage": 250.0, "popularity": 85.0, "movie_status": "Released", "data_source": "Test"},
        # Case 4 & 6: Rating below zero, Negative budget
        {"movie_id": "M4", "movie_title": "Film Four", "release_date": "2020-04-01", "release_year": 2020, "release_month": 4, "genre": "sci-fi", "country": "USA", "director": "Dir D", "production_company": "Comp D", "runtime": 105, "imdb_rating": -2.5, "vote_count": 300, "budget": -8000000, "domestic_revenue": 10000000, "international_revenue": 10000000, "worldwide_revenue": 20000000, "currency": "USD", "profit": 12000000, "roi_percentage": 150.0, "popularity": 65.0, "movie_status": "Released", "data_source": "Test"},
        # Case 5 & 7: Rating above ten, Negative revenue
        {"movie_id": "M5", "movie_title": "Film Five", "release_date": "2020-05-01", "release_year": 2020, "release_month": 5, "genre": "DRAMA", "country": "uk", "director": "Dir E", "production_company": "Comp E", "runtime": 130, "imdb_rating": 15.0, "vote_count": 400, "budget": 12000000, "domestic_revenue": -5000000, "international_revenue": 15000000, "worldwide_revenue": -10000000, "currency": "USD", "profit": -2000000, "roi_percentage": -16.67, "popularity": 55.0, "movie_status": "Released", "data_source": "Test"},
        # Case 8: Invalid release date
        {"movie_id": "M6", "movie_title": "Film Six", "release_date": "invalid_date_str", "release_year": 2018, "release_month": 6, "genre": "Action", "country": "France", "director": "Dir F", "production_company": "Comp F", "runtime": 100, "imdb_rating": 6.8, "vote_count": 1500, "budget": 15000000, "domestic_revenue": 8000000, "international_revenue": 12000000, "worldwide_revenue": 20000000, "currency": "USD", "profit": 5000000, "roi_percentage": 33.33, "popularity": 68.0, "movie_status": "Released", "data_source": "Test"},
        # Case 9: Invalid runtime
        {"movie_id": "M7", "movie_title": "Film Seven", "release_date": "2020-07-01", "release_year": 2020, "release_month": 7, "genre": "Horror", "country": "Germany", "director": "Dir G", "production_company": "Comp G", "runtime": -45, "imdb_rating": 6.2, "vote_count": 800, "budget": 6000000, "domestic_revenue": 4000000, "international_revenue": 4000000, "worldwide_revenue": 8000000, "currency": "USD", "profit": 2000000, "roi_percentage": 33.33, "popularity": 58.0, "movie_status": "Released", "data_source": "Test"},
        # Case 10: Missing genre
        {"movie_id": "M8", "movie_title": "Film Eight", "release_date": "2020-08-01", "release_year": 2020, "release_month": 8, "genre": np.nan, "country": "Canada", "director": "Dir H", "production_company": "Comp H", "runtime": 115, "imdb_rating": 6.5, "vote_count": 900, "budget": 7000000, "domestic_revenue": 5000000, "international_revenue": 5000000, "worldwide_revenue": 10000000, "currency": "USD", "profit": 3000000, "roi_percentage": 42.86, "popularity": 62.0, "movie_status": "Released", "data_source": "Test"}
    ]
    return pd.DataFrame(data)

def test_missing_budget_remediation(sample_corrupted_df):
    """Test 1: Missing budgets are safely imputed with non-zero values."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    m2 = cleaned[cleaned["movie_id"] == "M2"].iloc[0]
    assert pd.notna(m2["budget"])
    assert m2["budget"] > 0

def test_missing_rating_remediation(sample_corrupted_df):
    """Test 2: Missing ratings are safely imputed with valid median."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    m3 = cleaned[cleaned["movie_id"] == "M3"].iloc[0]
    assert pd.notna(m3["imdb_rating"])
    assert 0.0 <= m3["imdb_rating"] <= 10.0

def test_duplicate_movie_id_removal(sample_corrupted_df):
    """Test 3: Duplicate IDs are purged."""
    cleaned, metrics = clean_movie_data(sample_corrupted_df)
    assert metrics["duplicates_removed"] == 1
    assert cleaned["movie_id"].duplicated().sum() == 0

def test_rating_below_zero(sample_corrupted_df):
    """Test 4: Ratings below 0 are adjusted into [0, 10]."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    assert (cleaned["imdb_rating"] < 0.0).sum() == 0

def test_rating_above_ten(sample_corrupted_df):
    """Test 5: Ratings above 10 are adjusted into [0, 10]."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    assert (cleaned["imdb_rating"] > 10.0).sum() == 0

def test_negative_budget_correction(sample_corrupted_df):
    """Test 6: Negative budget is transformed to absolute value."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    assert (cleaned["budget"] < 0).sum() == 0

def test_negative_revenue_correction(sample_corrupted_df):
    """Test 7: Negative revenue is transformed to absolute value."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    assert (cleaned["worldwide_revenue"] < 0).sum() == 0

def test_invalid_release_date(sample_corrupted_df):
    """Test 8: Invalid release dates are parsed or reconstructed."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    m6 = cleaned[cleaned["movie_id"] == "M6"].iloc[0]
    assert pd.notna(pd.to_datetime(m6["release_date"], errors="coerce"))

def test_invalid_runtime(sample_corrupted_df):
    """Test 9: Invalid runtimes are imputed with positive duration."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    m7 = cleaned[cleaned["movie_id"] == "M7"].iloc[0]
    assert m7["runtime"] > 0
    assert 40 <= m7["runtime"] <= 360

def test_missing_genre(sample_corrupted_df):
    """Test 10: Missing genre is imputed with valid canonical category."""
    cleaned, _ = clean_movie_data(sample_corrupted_df)
    m8 = cleaned[cleaned["movie_id"] == "M8"].iloc[0]
    assert pd.notna(m8["genre"])
    assert m8["genre"] in ["Action", "Comedy", "Drama", "Sci-Fi", "Horror"]
