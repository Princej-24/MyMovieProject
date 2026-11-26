"""
Financial Analysis Module
Handles profit metrics, safe ROI calculations, budget categorization, and profitability tiers.
"""

import numpy as np
import pandas as pd
from typing import Dict, Any

def add_financial_categories(df: pd.DataFrame) -> pd.DataFrame:
    """
    Appends financial tier classifications and budget bands.
    """
    df_fin = df.copy()

    # 1. Budget Bands
    # Micro: < $5M, Low: $5M - $25M, Medium: $25M - $75M, High: $75M - $150M, Blockbuster: > $150M
    def categorize_budget(b):
        if pd.isna(b) or b <= 0:
            return "Undefined"
        elif b < 5000000:
            return "Micro Budget (< $5M)"
        elif b < 25000000:
            return "Low Budget ($5M - $25M)"
        elif b < 75000000:
            return "Medium Budget ($25M - $75M)"
        elif b < 150000000:
            return "High Budget ($75M - $150M)"
        else:
            return "Blockbuster ($150M+)"

    df_fin["budget_band"] = df_fin["budget"].apply(categorize_budget)

    # 2. Profitability Status
    def categorize_profitability(profit):
        if pd.isna(profit):
            return "Unknown"
        elif profit < -10000000:
            return "Heavy Loss (< -$10M)"
        elif profit < 0:
            return "Moderate Loss (-$10M - $0)"
        elif profit == 0:
            return "Breakeven"
        elif profit < 50000000:
            return "Modest Profit ($0 - $50M)"
        elif profit < 200000000:
            return "High Profit ($50M - $200M)"
        else:
            return "Blockbuster Hit ($200M+)"

    df_fin["profitability_tier"] = df_fin["profit"].apply(categorize_profitability)

    # 3. ROI Multiplier Tier
    def categorize_roi(roi):
        if pd.isna(roi):
            return "No ROI"
        elif roi < 0:
            return "Negative ROI (Loss)"
        elif roi < 100:
            return "Low ROI (0% - 100%)"
        elif roi < 300:
            return "Strong ROI (100% - 300%)"
        elif roi < 1000:
            return "Exceptional ROI (300% - 1000%)"
        else:
            return "Phenomenal ROI (> 1000%)"

    df_fin["roi_tier"] = df_fin["roi_percentage"].apply(categorize_roi)

    return df_fin

def calculate_macro_financial_kpis(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Computes top-level financial metrics across the dataset.
    """
    valid_roi = df["roi_percentage"].dropna()
    return {
        "total_movies": int(len(df)),
        "total_budget": int(df["budget"].sum()),
        "total_worldwide_revenue": int(df["worldwide_revenue"].sum()),
        "total_domestic_revenue": int(df["domestic_revenue"].sum()),
        "total_international_revenue": int(df["international_revenue"].sum()),
        "total_simplified_profit": int(df["profit"].sum()),
        "average_imdb_rating": round(float(df["imdb_rating"].mean()), 2),
        "average_budget": int(round(df["budget"].mean())),
        "average_roi": round(float(valid_roi.mean()), 2),
        "median_roi": round(float(valid_roi.median()), 2),
        "highest_grossing_movie": df.loc[df["worldwide_revenue"].idxmax()]["movie_title"],
        "highest_rated_movie_all": df.loc[df["imdb_rating"].idxmax()]["movie_title"],
        "highest_rated_movie_1000votes": df[df["vote_count"] >= 1000].sort_values("imdb_rating", ascending=False).iloc[0]["movie_title"]
    }
