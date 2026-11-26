"""
Production Company Analysis Module
Analyzes movie studios and production houses across box-office revenue and capital returns.
"""

import pandas as pd

def get_top_studios_by_revenue(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    """
    Ranks production houses by cumulative global box-office earnings.
    """
    filtered = df[df["production_company"] != "Independent / Unknown"]
    grouped = filtered.groupby("production_company").agg(
        movie_count=("movie_id", "count"),
        total_revenue=("worldwide_revenue", "sum"),
        total_budget=("budget", "sum"),
        total_profit=("profit", "sum"),
        avg_roi=("roi_percentage", "mean"),
        avg_rating=("imdb_rating", "mean")
    ).reset_index()

    grouped["profit_margin_pct"] = (grouped["total_profit"] / grouped["total_revenue"] * 100.0).round(2)
    grouped["avg_roi"] = grouped["avg_roi"].round(2)
    grouped["avg_rating"] = grouped["avg_rating"].round(2)

    return grouped.sort_values(by="total_revenue", ascending=False).head(top_n)

def get_studio_portfolio(df: pd.DataFrame, studio_name: str) -> pd.DataFrame:
    """
    Retrieves all catalog movies produced by a specific studio.
    """
    portfolio = df[df["production_company"] == studio_name].sort_values(by="worldwide_revenue", ascending=False)
    cols = ["movie_id", "movie_title", "release_year", "genre", "director", "budget", "worldwide_revenue", "profit", "roi_percentage", "imdb_rating"]
    return portfolio[cols]
