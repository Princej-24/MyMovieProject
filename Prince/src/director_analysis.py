"""
Director Performance Analysis Module
Evaluates director careers across box-office gross, average IMDb rating, and profitability.
"""

import pandas as pd

def get_top_directors_by_revenue(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """
    Ranks directors by cumulative global box-office revenue.
    """
    filtered = df[df["director"] != "Unknown Director"]
    grouped = filtered.groupby("director").agg(
        movie_count=("movie_id", "count"),
        total_revenue=("worldwide_revenue", "sum"),
        avg_revenue=("worldwide_revenue", "mean"),
        total_profit=("profit", "sum"),
        avg_rating=("imdb_rating", "mean"),
        avg_roi=("roi_percentage", "mean")
    ).reset_index()

    grouped["avg_rating"] = grouped["avg_rating"].round(2)
    grouped["avg_roi"] = grouped["avg_roi"].round(2)
    grouped["avg_revenue"] = grouped["avg_revenue"].round(0).astype("int64")
    
    return grouped.sort_values(by="total_revenue", ascending=False).head(top_n)

def get_top_directors_by_rating(df: pd.DataFrame, min_movies: int = 5, top_n: int = 15) -> pd.DataFrame:
    """
    Ranks directors by average IMDb rating with minimum film count filter.
    """
    filtered = df[df["director"] != "Unknown Director"]
    grouped = filtered.groupby("director").agg(
        movie_count=("movie_id", "count"),
        avg_rating=("imdb_rating", "mean"),
        total_revenue=("worldwide_revenue", "sum")
    ).reset_index()

    qualified = grouped[grouped["movie_count"] >= min_movies]
    qualified["avg_rating"] = qualified["avg_rating"].round(2)
    return qualified.sort_values(by="avg_rating", ascending=False).head(top_n)

def get_director_filmography(df: pd.DataFrame, director_name: str) -> pd.DataFrame:
    """
    Retrieves full filmography and financial performance for a specific director.
    """
    director_films = df[df["director"] == director_name].sort_values(by="release_year", ascending=False)
    cols = ["movie_id", "movie_title", "release_year", "genre", "budget", "worldwide_revenue", "profit", "roi_percentage", "imdb_rating"]
    return director_films[cols]
