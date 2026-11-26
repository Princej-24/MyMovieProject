"""
Exploratory Data Analysis (EDA) Module
Generates production-grade analytical charts for cinema performance trends.
"""

import os
os.environ["MPLCONFIGDIR"] = os.path.abspath("visualizations/.cache")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Configure standard cinema styling
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#cccccc"
plt.rcParams["axes.linewidth"] = 0.8

def generate_all_eda_charts(df: pd.DataFrame, output_dir: str = "visualizations") -> dict:
    """
    Renders and exports all 15 core analytical visualizations.
    """
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(os.path.join(output_dir, ".cache"), exist_ok=True)
    generated_charts = {}

    # 1. Releases by Year
    plt.figure(figsize=(12, 5))
    yearly_counts = df.groupby("release_year")["movie_id"].count()
    plt.plot(yearly_counts.index, yearly_counts.values, marker="o", color="#1f77b4", linewidth=2.5, markersize=4)
    plt.title("Movie Releases per Year (1980 - 2025)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Release Year", fontsize=11)
    plt.ylabel("Number of Releases", fontsize=11)
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "01_releases_by_year.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["releases_by_year"] = chart_path

    # 2. Releases by Genre
    plt.figure(figsize=(12, 6))
    genre_counts = df["genre"].value_counts().sort_values(ascending=True)
    colors = sns.color_palette("viridis", len(genre_counts))
    plt.barh(genre_counts.index, genre_counts.values, color=colors)
    plt.title("Total Movie Releases by Genre", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Movie Count", fontsize=11)
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "02_releases_by_genre.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["releases_by_genre"] = chart_path

    # 3. Average Rating by Genre
    plt.figure(figsize=(12, 6))
    genre_ratings = df.groupby("genre")["imdb_rating"].mean().sort_values(ascending=True)
    plt.barh(genre_ratings.index, genre_ratings.values, color="#2ca02c")
    plt.xlim(0, 10)
    plt.title("Average IMDb Rating by Genre (Scale 0-10)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Average Rating", fontsize=11)
    for idx, val in enumerate(genre_ratings.values):
        plt.text(val + 0.1, idx, f"{val:.2f}", va="center", fontsize=9, fontweight="bold")
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "03_avg_rating_by_genre.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["avg_rating_by_genre"] = chart_path

    # 4. Worldwide Revenue by Year
    plt.figure(figsize=(12, 5))
    yearly_rev = df.groupby("release_year")["worldwide_revenue"].sum() / 1e9
    plt.bar(yearly_rev.index, yearly_rev.values, color="#ff7f0e", width=0.7)
    plt.title("Total Worldwide Box-Office Revenue by Release Year (in Billions USD)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Release Year", fontsize=11)
    plt.ylabel("Revenue ($B USD)", fontsize=11)
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "04_revenue_by_year.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["revenue_by_year"] = chart_path

    # 5. Domestic vs International Revenue Split
    plt.figure(figsize=(8, 8))
    total_dom = df["domestic_revenue"].sum()
    total_intl = df["international_revenue"].sum()
    plt.pie([total_dom, total_intl], labels=["Domestic Revenue", "International Revenue"],
            autopct="%1.1f%%", startangle=140, colors=["#1f77b4", "#aec7e8"],
            explode=(0.04, 0), textprops={"fontsize": 12, "fontweight": "bold"})
    plt.title("Global Box-Office Revenue Market Share", fontsize=14, fontweight="bold", pad=15)
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "05_domestic_vs_international.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["domestic_vs_international"] = chart_path

    # 6. Budget vs Worldwide Revenue
    plt.figure(figsize=(10, 6))
    sub = df.sample(min(2000, len(df)), random_state=42)
    plt.scatter(sub["budget"] / 1e6, sub["worldwide_revenue"] / 1e6, alpha=0.4, color="#9467bd", edgecolors="none")
    plt.plot([0, 350], [0, 350], linestyle="--", color="red", label="Breakeven Line (Rev = Budget)")
    plt.title("Production Budget vs Worldwide Revenue ($M USD)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Budget ($M USD)", fontsize=11)
    plt.ylabel("Worldwide Revenue ($M USD)", fontsize=11)
    plt.legend()
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "06_budget_vs_revenue.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["budget_vs_revenue"] = chart_path

    # 7. Rating vs Worldwide Revenue
    plt.figure(figsize=(10, 6))
    plt.scatter(sub["imdb_rating"], sub["worldwide_revenue"] / 1e6, alpha=0.35, color="#d62728", edgecolors="none")
    plt.title("IMDb Rating vs Worldwide Revenue", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("IMDb Rating", fontsize=11)
    plt.ylabel("Worldwide Revenue ($M USD)", fontsize=11)
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "07_rating_vs_revenue.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["rating_vs_revenue"] = chart_path

    # 8. Profit Distribution
    plt.figure(figsize=(11, 5))
    profits_m = df["profit"] / 1e6
    plt.hist(profits_m, bins=50, color="#8c564b", edgecolor="black", alpha=0.75)
    plt.axvline(0, color="red", linestyle="--", linewidth=1.5, label="Breakeven ($0)")
    plt.title("Movie Profit Distribution ($M USD)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Profit ($M USD)", fontsize=11)
    plt.ylabel("Frequency", fontsize=11)
    plt.legend()
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "08_profit_distribution.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["profit_distribution"] = chart_path

    # 9. ROI Distribution (Capped at 1500% for readability)
    plt.figure(figsize=(11, 5))
    valid_rois = df["roi_percentage"].dropna()
    clipped_rois = valid_rois.clip(-100, 1200)
    plt.hist(clipped_rois, bins=50, color="#e377c2", edgecolor="black", alpha=0.75)
    plt.axvline(0, color="red", linestyle="--", linewidth=1.5, label="0% ROI (Capital Recovery)")
    plt.title("Return On Investment (ROI %) Distribution (Capped at 1,200%)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("ROI Percentage (%)", fontsize=11)
    plt.ylabel("Frequency", fontsize=11)
    plt.legend()
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "09_roi_distribution.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["roi_distribution"] = chart_path

    # 10. Runtime Distribution
    plt.figure(figsize=(10, 5))
    plt.hist(df["runtime"], bins=40, color="#7f7f7f", edgecolor="black", alpha=0.75)
    plt.axvline(df["runtime"].median(), color="blue", linestyle="--", label=f"Median Runtime ({int(df['runtime'].median())} min)")
    plt.title("Theatrical Runtime Distribution (Minutes)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Runtime (Minutes)", fontsize=11)
    plt.ylabel("Frequency", fontsize=11)
    plt.legend()
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "10_runtime_distribution.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["runtime_distribution"] = chart_path

    # 11. Top 10 Directors by Total Worldwide Revenue
    plt.figure(figsize=(12, 6))
    top_dirs = df[df["director"] != "Unknown Director"].groupby("director")["worldwide_revenue"].sum().sort_values(ascending=False).head(10) / 1e9
    plt.barh(top_dirs.index[::-1], top_dirs.values[::-1], color="#17becf")
    plt.title("Top 10 Directors by Cumulative Worldwide Revenue ($B USD)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Total Box Office ($B USD)", fontsize=11)
    for idx, val in enumerate(top_dirs.values[::-1]):
        plt.text(val + 0.1, idx, f"${val:.2f}B", va="center", fontsize=9, fontweight="bold")
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "11_top_directors_revenue.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["top_directors_revenue"] = chart_path

    # 12. Top 10 Studios by Cumulative Revenue
    plt.figure(figsize=(12, 6))
    top_studios = df[df["production_company"] != "Independent / Unknown"].groupby("production_company")["worldwide_revenue"].sum().sort_values(ascending=False).head(10) / 1e9
    plt.barh(top_studios.index[::-1], top_studios.values[::-1], color="#bcbd22")
    plt.title("Top 10 Production Companies by Cumulative Worldwide Revenue ($B USD)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Total Box Office ($B USD)", fontsize=11)
    for idx, val in enumerate(top_studios.values[::-1]):
        plt.text(val + 0.2, idx, f"${val:.2f}B", va="center", fontsize=9, fontweight="bold")
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "12_top_studios_revenue.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["top_studios_revenue"] = chart_path

    # 13. Country-wise Movie Production
    plt.figure(figsize=(12, 5))
    country_counts = df["country"].value_counts().head(10).sort_values(ascending=True)
    plt.barh(country_counts.index, country_counts.values, color="#393b79")
    plt.title("Top 10 Movie Producing Countries", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Number of Films", fontsize=11)
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "13_country_production.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["country_production"] = chart_path

    # 14. Top 10 Highest-Grossing Movies of All Time
    plt.figure(figsize=(12, 6))
    top_grossing = df.sort_values("worldwide_revenue", ascending=False).head(10)
    labels = [f"{row['movie_title']} ({row['release_year']})" for _, row in top_grossing.iterrows()]
    rev_billions = top_grossing["worldwide_revenue"].values / 1e9
    plt.barh(labels[::-1], rev_billions[::-1], color="#005b96")
    plt.title("Top 10 Highest-Grossing Movies Worldwide ($B USD)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Worldwide Gross ($B USD)", fontsize=11)
    for idx, val in enumerate(rev_billions[::-1]):
        plt.text(val + 0.05, idx, f"${val:.2f}B", va="center", fontsize=9, fontweight="bold")
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "14_highest_grossing_movies.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["highest_grossing_movies"] = chart_path

    # 15. Top 10 Highest-Rated Movies (Vote Count >= 1,000 threshold enforced)
    plt.figure(figsize=(12, 6))
    top_rated = df[df["vote_count"] >= 1000].sort_values("imdb_rating", ascending=False).head(10)
    r_labels = [f"{row['movie_title']} ({row['release_year']})" for _, row in top_rated.iterrows()]
    ratings = top_rated["imdb_rating"].values
    plt.barh(r_labels[::-1], ratings[::-1], color="#2b8cbe")
    plt.xlim(0, 10)
    plt.title("Top 10 Highest-Rated Movies (IMDb Vote Count >= 1,000)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("IMDb Rating (0 - 10)", fontsize=11)
    for idx, val in enumerate(ratings[::-1]):
        plt.text(val + 0.1, idx, f"{val:.1f} ★", va="center", fontsize=9, fontweight="bold")
    plt.tight_layout()
    chart_path = os.path.join(output_dir, "15_highest_rated_movies_threshold.png")
    plt.savefig(chart_path, dpi=200)
    plt.close()
    generated_charts["highest_rated_movies"] = chart_path

    return generated_charts

if __name__ == "__main__":
    df_clean = pd.read_csv("data/processed/cleaned_movies.csv")
    charts = generate_all_eda_charts(df_clean)
    print(f"Successfully generated {len(charts)} EDA visualizations!")
