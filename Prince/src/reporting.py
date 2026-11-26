"""
Reporting & Reconciliation Module
Produces structured executive summaries and cross-tool metric audit tables.
"""

import pandas as pd
from typing import Dict, Any

def generate_reconciliation_metrics(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Calculates standardized cross-tool metrics for Python baseline.
    """
    valid_roi = df["roi_percentage"].dropna()
    return {
        "Total Movies": len(df),
        "Total Worldwide Revenue": int(df["worldwide_revenue"].sum()),
        "Total Domestic Revenue": int(df["domestic_revenue"].sum()),
        "Total International Revenue": int(df["international_revenue"].sum()),
        "Total Budget": int(df["budget"].sum()),
        "Total Simplified Profit": int(df["profit"].sum()),
        "Average IMDb Rating": round(float(df["imdb_rating"].mean()), 2),
        "Average ROI Percentage": round(float(valid_roi.mean()), 2)
    }
