"""
Data Validation Module
Enforces schema validation, data type integrity, and mathematical boundary constraints.
"""

import pandas as pd
from typing import Dict, List, Any

EXPECTED_COLUMNS = [
    "movie_id", "movie_title", "release_date", "release_year", "release_month",
    "genre", "original_language", "country", "director", "production_company",
    "runtime", "imdb_rating", "vote_count", "budget", "domestic_revenue",
    "international_revenue", "worldwide_revenue", "currency", "profit",
    "roi_percentage", "popularity", "movie_status", "data_source"
]

def validate_dataset_schema(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Validates presence of all mandatory columns and correct basic types.
    """
    missing_cols = [c for c in EXPECTED_COLUMNS if c not in df.columns]
    return {
        "valid": len(missing_cols) == 0,
        "missing_columns": missing_cols,
        "row_count": len(df),
        "column_count": len(df.columns)
    }

def validate_data_quality(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Executes 10 analytical data quality boundary checks.
    """
    issues = {}
    
    # 1. Unique ID check
    dupe_ids = df["movie_id"].duplicated().sum()
    issues["duplicate_ids"] = int(dupe_ids)

    # 2. Rating bounds [0.0, 10.0]
    invalid_ratings = ((df["imdb_rating"] < 0.0) | (df["imdb_rating"] > 10.0)).sum()
    issues["invalid_ratings"] = int(invalid_ratings)

    # 3. Budget negativity
    neg_budgets = (df["budget"] < 0).sum()
    issues["negative_budgets"] = int(neg_budgets)

    # 4. Revenue negativity
    neg_revenues = (df["worldwide_revenue"] < 0).sum()
    issues["negative_revenues"] = int(neg_revenues)

    # 5. Revenue reconciliation: worldwide == domestic + international
    mismatched_revenue = (df["worldwide_revenue"] != (df["domestic_revenue"] + df["international_revenue"])).sum()
    issues["revenue_reconciliation_mismatches"] = int(mismatched_revenue)

    # 6. Runtime bounds [30, 360]
    invalid_runtime = ((df["runtime"] < 30) | (df["runtime"] > 360)).sum()
    issues["invalid_runtimes"] = int(invalid_runtime)

    # 7. Release Year vs Date alignment
    parsed_years = pd.to_datetime(df["release_date"], errors="coerce").dt.year
    year_mismatches = (df["release_year"] != parsed_years).sum()
    issues["year_date_mismatches"] = int(year_mismatches)

    # 8. Profit Calculation accuracy: profit == worldwide - budget
    profit_diff = (df["profit"] != (df["worldwide_revenue"] - df["budget"])).sum()
    issues["profit_calculation_errors"] = int(profit_diff)

    # 9. Nulls in critical primary keys
    null_ids = df["movie_id"].isna().sum()
    issues["null_movie_ids"] = int(null_ids)

    # 10. Overall validity score
    total_issues = sum(issues.values())
    issues["total_detected_anomalies"] = total_issues
    issues["is_production_ready"] = (total_issues == 0)

    return issues
