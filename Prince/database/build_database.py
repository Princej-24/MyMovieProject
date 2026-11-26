"""
SQLite Database Builder and Star Schema Ingestion Pipeline
Builds database/sqlite/movie_analytics.db from data/processed/cleaned_movies.csv
"""

import os
import sqlite3
import pandas as pd

DB_PATH = os.path.join("database", "sqlite", "movie_analytics.db")
CSV_PATH = os.path.join("data", "processed", "cleaned_movies.csv")
SQL_DIR = os.path.join("database", "sql")

def build_star_schema_database():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    # 1. Connect to SQLite
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 2. Execute Table DDL
    with open(os.path.join(SQL_DIR, "01_create_tables.sql"), "r", encoding="utf-8") as f:
        ddl_script = f.read()
    cursor.executescript(ddl_script)
    conn.commit()
    print("Database tables created successfully.")

    # 3. Load Cleaned Dataset
    df = pd.read_csv(CSV_PATH)
    print(f"Loaded cleaned dataset with {len(df)} records.")

    # 4. Populate DIM_MOVIE
    dim_movie = df[["movie_id", "movie_title", "runtime", "popularity", "movie_status", "data_source"]].copy()
    dim_movie.drop_duplicates(subset=["movie_id"], inplace=True)
    dim_movie.to_sql("DIM_MOVIE", conn, if_exists="append", index=False)
    
    # Read back to get movie_key mapping
    df_dim_movie = pd.read_sql("SELECT movie_key, movie_id FROM DIM_MOVIE", conn)
    movie_map = dict(zip(df_dim_movie["movie_id"], df_dim_movie["movie_key"]))

    # 5. Populate DIM_DATE
    df["full_date"] = pd.to_datetime(df["release_date"])
    df["date_key"] = df["full_date"].dt.strftime("%Y%m%d").astype(int)
    
    dim_date = pd.DataFrame({
        "date_key": df["date_key"],
        "full_date": df["release_date"],
        "release_year": df["release_year"],
        "release_month": df["release_month"],
        "month_name": df["full_date"].dt.strftime("%B"),
        "decade": (df["release_year"] // 10 * 10).astype(str) + "s"
    }).drop_duplicates(subset=["date_key"])
    dim_date.to_sql("DIM_DATE", conn, if_exists="append", index=False)

    # 6. Populate DIM_GENRE
    genres = sorted(df["genre"].dropna().unique())
    dim_genre = pd.DataFrame({"genre_name": genres})
    dim_genre.to_sql("DIM_GENRE", conn, if_exists="append", index=False)
    df_dim_genre = pd.read_sql("SELECT genre_key, genre_name FROM DIM_GENRE", conn)
    genre_map = dict(zip(df_dim_genre["genre_name"], df_dim_genre["genre_key"]))

    # 7. Populate DIM_DIRECTOR
    directors = sorted(df["director"].dropna().unique())
    dim_director = pd.DataFrame({"director_name": directors})
    dim_director.to_sql("DIM_DIRECTOR", conn, if_exists="append", index=False)
    df_dim_director = pd.read_sql("SELECT director_key, director_name FROM DIM_DIRECTOR", conn)
    director_map = dict(zip(df_dim_director["director_name"], df_dim_director["director_key"]))

    # 8. Populate DIM_PRODUCTION_COMPANY
    companies = sorted(df["production_company"].dropna().unique())
    dim_company = pd.DataFrame({"company_name": companies})
    dim_company.to_sql("DIM_PRODUCTION_COMPANY", conn, if_exists="append", index=False)
    df_dim_company = pd.read_sql("SELECT production_company_key, company_name FROM DIM_PRODUCTION_COMPANY", conn)
    company_map = dict(zip(df_dim_company["company_name"], df_dim_company["production_company_key"]))

    # 9. Populate DIM_COUNTRY
    countries = df[["country", "original_language"]].drop_duplicates(subset=["country"]).copy()
    countries.rename(columns={"country": "country_name"}, inplace=True)
    countries.to_sql("DIM_COUNTRY", conn, if_exists="append", index=False)
    df_dim_country = pd.read_sql("SELECT country_key, country_name FROM DIM_COUNTRY", conn)
    country_map = dict(zip(df_dim_country["country_name"], df_dim_country["country_key"]))

    # 10. Populate FACT_MOVIE_PERFORMANCE
    fact_df = pd.DataFrame({
        "movie_id": df["movie_id"],
        "movie_key": df["movie_id"].map(movie_map),
        "date_key": df["date_key"],
        "genre_key": df["genre"].map(genre_map),
        "director_key": df["director"].map(director_map),
        "production_company_key": df["production_company"].map(company_map),
        "country_key": df["country"].map(country_map),
        "budget": df["budget"],
        "domestic_revenue": df["domestic_revenue"],
        "international_revenue": df["international_revenue"],
        "worldwide_revenue": df["worldwide_revenue"],
        "profit": df["profit"],
        "roi_percentage": df["roi_percentage"],
        "imdb_rating": df["imdb_rating"],
        "vote_count": df["vote_count"]
    })
    
    fact_df.to_sql("FACT_MOVIE_PERFORMANCE", conn, if_exists="append", index=False)
    conn.commit()
    print(f"FACT_MOVIE_PERFORMANCE populated with {len(fact_df)} records.")

    # 11. Create Analytical Views
    with open(os.path.join(SQL_DIR, "10_views.sql"), "r", encoding="utf-8") as f:
        views_script = f.read()
    cursor.executescript(views_script)
    conn.commit()
    print("Analytical Views created successfully.")

    # 12. Verify Database Integrity
    cursor.execute("SELECT COUNT(*) FROM FACT_MOVIE_PERFORMANCE")
    fact_count = cursor.fetchone()[0]
    cursor.execute("SELECT total_movies, total_worldwide_revenue FROM VW_EXECUTIVE_SUMMARY")
    view_stats = cursor.fetchone()
    
    print("\n--- DATABASE AUDIT SUMMARY ---")
    print(f"SQLite DB Location: {DB_PATH}")
    print(f"Fact Rows Count: {fact_count}")
    print(f"View Total Movies: {view_stats[0]}")
    print(f"View Total Worldwide Revenue: ${view_stats[1]:,}")
    
    conn.close()
    return DB_PATH

if __name__ == "__main__":
    build_star_schema_database()
