"""
Genre Analysis Module
Analyzes cinematographic genres across box-office revenue, budgets, ratings, and profitability.
"""

import pandas as pd

def get_genre_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Computes aggregated performance metrics grouped by movie genre.
    """
    summary = df.groupby("genre").agg(
        total_movies=("movie_id", "count"),
        total_revenue=("worldwide_revenue", "sum"),
        avg_revenue=("worldwide_revenue", "mean"),
        total_budget=("budget", "sum"),
        avg_budget=("budget", "mean"),
        total_profit=("profit", "sum"),
        avg_roi=("roi_percentage", "mean"),
        avg_rating=("imdb_rating", "mean")
    ).reset_index()

    summary["market_share_pct"] = (summary["total_revenue"] / summary["total_revenue"].sum()) * 100.0
    summary["market_share_pct"] = summary["market_share_pct"].round(2)
    summary["avg_roi"] = summary["avg_roi"].round(2)
    summary["avg_rating"] = summary["avg_rating"].round(2)
    summary["avg_revenue"] = summary["avg_revenue"].round(0).astype("int64")
    summary["avg_budget"] = summary["avg_budget"].round(0).astype("int64")

    return summary.sort_values(by="total_revenue", ascending=False)

def get_genre_trends_over_time(df: pd.DataFrame, top_n_genres: int = 5) -> pd.DataFrame:
    """
    Tracks annual box-office revenue trends for top genres over time.
    """
    top_genres = df.groupby("genre")["worldwide_revenue"].sum().nlargest(top_n_genres).index.tolist()
    filtered = df[df["genre"].isin(top_genres)]
    pivot_trends = filtered.pivot_table(
        index="release_year",
        columns="genre",
        values="worldwide_revenue",
        aggfunc="sum",
        fill_value=0
    )
    return pivot_trends
