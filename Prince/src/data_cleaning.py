"""
Data Cleaning Module for Cinema Intelligence Platform
Cleans raw movie records and resolves the 14 controlled data quality issues.
"""

import re
import numpy as np
import pandas as pd
from typing import Tuple, Dict, Any

GENRE_MAP = {
    "sci-fi": "Sci-Fi", "sci fi": "Sci-Fi", "scifi": "Sci-Fi", "science-fiction": "Sci-Fi",
    "action": "Action", "act.": "Action",
    "comedy": "Comedy", "comedie": "Comedy",
    "drama": "Drama",
    "animation": "Animation", "animated": "Animation",
    "adventure": "Adventure", "thriller": "Thriller", "romance": "Romance",
    "horror": "Horror", "crime": "Crime", "fantasy": "Fantasy", "biography": "Biography",
    "mystery": "Mystery", "family": "Family", "war": "War", "western": "Western"
}

COUNTRY_MAP = {
    "usa": "United States", "u.s.a.": "United States", "us": "United States",
    "united states of america": "United States", "united states": "United States",
    "uk": "United Kingdom", "u.k.": "United Kingdom", "britain": "United Kingdom",
    "great britain": "United Kingdom", "united kingdom": "United Kingdom",
    "france": "France", "germany": "Germany", "japan": "Japan",
    "south korea": "South Korea", "canada": "Canada", "australia": "Australia",
    "india": "India", "spain": "Spain", "italy": "Italy", "china": "China"
}

def clean_movie_data(df_raw: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Cleans raw movie data and returns cleaned DataFrame along with transformation metrics.
    """
    df = df_raw.copy()
    initial_rows = len(df)
    cleaning_metrics = {}

    if initial_rows == 0:
        cleaning_metrics["final_rows"] = 0
        cleaning_metrics["rows_dropped"] = 0
        return df, cleaning_metrics

    # 1. Deduplication on movie_id
    dupes_count = df.duplicated(subset=["movie_id"]).sum()
    df = df.drop_duplicates(subset=["movie_id"], keep="first")
    cleaning_metrics["duplicates_removed"] = int(dupes_count)

    # 2. Handle missing/invalid release dates
    def parse_valid_date(val):
        if pd.isna(val):
            return pd.NaT
        try:
            val_str = str(val).strip()
            # Check pattern YYYY-MM-DD
            if re.match(r"^\d{4}-\d{2}-\d{2}$", val_str):
                return pd.to_datetime(val_str, errors="coerce")
            return pd.NaT
        except Exception:
            return pd.NaT

    df["parsed_date"] = df["release_date"].apply(parse_valid_date)
    invalid_dates_count = df["parsed_date"].isna().sum()
    cleaning_metrics["invalid_or_missing_dates"] = int(invalid_dates_count)

    # Impute missing release date from release_year or median fallback
    median_date = pd.to_datetime("2010-06-15")
    df["release_date"] = df.apply(
        lambda r: f"{int(r['release_year'])}-06-15" if (pd.isna(r["parsed_date"]) and pd.notna(r["release_year"]) and 1970 <= r["release_year"] <= 2026)
        else (r["parsed_date"].strftime("%Y-%m-%d") if pd.notna(r["parsed_date"]) else "2010-06-15"),
        axis=1
    )
    df["parsed_date"] = pd.to_datetime(df["release_date"])
    
    # Reconcile release_year and release_month with validated date
    df["release_year"] = df["parsed_date"].dt.year
    df["release_month"] = df["parsed_date"].dt.month
    df = df.drop(columns=["parsed_date"])

    # 3. Standardize Genre
    def normalize_genre(g):
        if pd.isna(g):
            return "Drama"
        clean_g = str(g).strip().lower()
        return GENRE_MAP.get(clean_g, str(g).strip().title())

    df["genre"] = df["genre"].apply(normalize_genre)

    # 4. Standardize Country
    def normalize_country(c):
        if pd.isna(c):
            return "United States"
        clean_c = str(c).strip().lower()
        return COUNTRY_MAP.get(clean_c, str(c).strip().title())

    df["country"] = df["country"].apply(normalize_country)

    # 5. Handle missing Director and Production Company
    df["director"] = df["director"].fillna("Unknown Director").astype(str).str.strip()
    df["production_company"] = df["production_company"].fillna("Independent / Unknown").astype(str).str.strip()

    # 6. Validate Ratings (Must be 0.0 to 10.0)
    invalid_ratings_mask = (df["imdb_rating"] < 0) | (df["imdb_rating"] > 10) | df["imdb_rating"].isna()
    cleaning_metrics["invalid_ratings_corrected"] = int(invalid_ratings_mask.sum())
    median_rating = round(df.loc[~invalid_ratings_mask, "imdb_rating"].median(), 1)
    df.loc[invalid_ratings_mask, "imdb_rating"] = median_rating

    # 7. Validate Runtime (Must be between 40 and 360 mins)
    invalid_runtime_mask = (df["runtime"] <= 0) | (df["runtime"] > 360) | df["runtime"].isna()
    cleaning_metrics["invalid_runtimes_corrected"] = int(invalid_runtime_mask.sum())
    median_runtime = int(df.loc[~invalid_runtime_mask, "runtime"].median())
    df.loc[invalid_runtime_mask, "runtime"] = median_runtime

    # 8. Sanitize Financials: Budget, Domestic, International, Worldwide
    # Negative budget correction
    neg_budget_mask = df["budget"] < 0
    cleaning_metrics["negative_budgets_corrected"] = int(neg_budget_mask.sum())
    df.loc[neg_budget_mask, "budget"] = df.loc[neg_budget_mask, "budget"].abs()

    # Missing budget imputation using genre median budget (and replace 0 with median)
    df["budget"] = df["budget"].replace(0, np.nan)
    missing_budget_mask = df["budget"].isna()
    cleaning_metrics["missing_budgets_imputed"] = int(missing_budget_mask.sum())
    genre_median_budgets = df.groupby("genre")["budget"].transform("median")
    df["budget"] = df["budget"].fillna(genre_median_budgets).fillna(25000000).astype("int64")

    # Negative revenue correction
    for col in ["domestic_revenue", "international_revenue", "worldwide_revenue"]:
        neg_mask = df[col] < 0
        df.loc[neg_mask, col] = df.loc[neg_mask, col].abs()

    # Revenue Reconciliation: Worldwide must equal Domestic + International
    rev_diff_mask = df["worldwide_revenue"] != (df["domestic_revenue"] + df["international_revenue"])
    cleaning_metrics["revenue_reconciled_records"] = int(rev_diff_mask.sum())
    
    # Recalculate worldwide from components or split correctly
    for idx in df[rev_diff_mask].index:
        dom = df.at[idx, "domestic_revenue"]
        intl = df.at[idx, "international_revenue"]
        ww = df.at[idx, "worldwide_revenue"]
        if pd.notna(dom) and pd.notna(intl) and (dom + intl > 0):
            df.at[idx, "worldwide_revenue"] = dom + intl
        elif pd.notna(ww) and ww > 0:
            df.at[idx, "domestic_revenue"] = int(ww * 0.4)
            df.at[idx, "international_revenue"] = int(ww * 0.6)

    # 9. Calculate Profit and Safe ROI
    df["profit"] = df["worldwide_revenue"] - df["budget"]
    # ROI: (profit / budget) * 100 with zero-budget protection
    df["roi_percentage"] = df.apply(
        lambda row: round((float(row["profit"]) / float(row["budget"])) * 100.0, 2) if row["budget"] > 0 else np.nan,
        axis=1
    )

    # Ensure vote_count and popularity bounds
    df["vote_count"] = df["vote_count"].fillna(500).astype("int64").clip(lower=0)
    df["popularity"] = df["popularity"].fillna(50.0).astype(float).clip(0.0, 100.0).round(1)
    df["movie_status"] = df["movie_status"].fillna("Released")
    df["currency"] = "USD"
    df["data_source"] = df["data_source"].fillna("Synthetic")

    cleaning_metrics["final_rows"] = len(df)
    cleaning_metrics["rows_dropped"] = initial_rows - len(df)

    return df, cleaning_metrics
