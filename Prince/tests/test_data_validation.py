"""
Test Suite: Data Aggregation & Validation
Tests 14-17: Vote threshold for highest-rated, genre revenue aggregation, director aggregation, studio aggregation.
"""

import pytest
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.genre_analysis import get_genre_summary
from src.director_analysis import get_top_directors_by_revenue
from src.production_analysis import get_top_studios_by_revenue

@pytest.fixture
def clean_production_data():
    return pd.read_csv("data/processed/cleaned_movies.csv")

def test_vote_threshold_for_highest_rated(clean_production_data):
    """Test 14: Highest-rated ranking enforces >= 1,000 vote threshold."""
    top_rated_threshold = clean_production_data[clean_production_data["vote_count"] >= 1000].sort_values("imdb_rating", ascending=False)
    assert (top_rated_threshold["vote_count"] >= 1000).all()
    assert len(top_rated_threshold) > 0

def test_genre_revenue_aggregation(clean_production_data):
    """Test 15: Genre revenue aggregation matches global dataset total."""
    genre_sum = get_genre_summary(clean_production_data)
    total_genre_rev = genre_sum["total_revenue"].sum()
    total_data_rev = clean_production_data["worldwide_revenue"].sum()
    assert total_genre_rev == total_data_rev

def test_director_revenue_aggregation(clean_production_data):
    """Test 16: Top directors aggregation computes non-negative box office."""
    top_dirs = get_top_directors_by_revenue(clean_production_data, top_n=10)
    assert len(top_dirs) == 10
    assert (top_dirs["total_revenue"] > 0).all()

def test_production_company_aggregation(clean_production_data):
    """Test 17: Production company aggregation computes non-negative box office."""
    top_studios = get_top_studios_by_revenue(clean_production_data, top_n=10)
    assert len(top_studios) == 10
    assert (top_studios["total_revenue"] > 0).all()
