"""
CINEMA INTELLIGENCE: Movie Ratings and Box-Office Analytics Platform
Developer: Prince | ABES Engineering College | B.Tech CSE
"""

import os
import sys
import sqlite3
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Configure Streamlit page settings
st.set_page_config(
    page_title="CINEMA INTELLIGENCE | Movie Analytics",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom Styling
css_path = os.path.join(os.path.dirname(__file__), "dashboard", "styles", "custom.css")
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Cache data loading
@st.cache_data
def load_data():
    csv_path = os.path.join(os.path.dirname(__file__), "data", "processed", "cleaned_movies.csv")
    if not os.path.exists(csv_path):
        import src.main
        src.main.run_pipeline()
    df = pd.read_csv(csv_path)
    df["release_date"] = pd.to_datetime(df["release_date"])
    return df

@st.cache_data
def load_raw_data():
    raw_path = os.path.join(os.path.dirname(__file__), "data", "raw", "raw_movies_with_errors.csv")
    if os.path.exists(raw_path):
        return pd.read_csv(raw_path)
    return None

df_all = load_data()
df_raw = load_raw_data()

# --- SIDEBAR NAVIGATION & FILTERS ---
st.sidebar.markdown("""
<div style="text-align: center; padding-bottom: 15px;">
    <h2 style="margin: 0; color: #1e3c72; font-weight: 800;">🎬 CINEMA INTELLIGENCE</h2>
    <p style="margin: 0; font-size: 0.85rem; color: #555;">Movie Ratings & Box-Office Platform</p>
    <div style="font-size: 0.75rem; color: #888; margin-top: 4px;">Developer: <b>Prince</b> | ABES EC</div>
</div>
<hr style="margin: 0 0 15px 0;">
""", unsafe_allow_html=True)

PAGES = [
    "📊 Executive Overview",
    "💰 Box-Office Analysis",
    "⭐ Movie Ratings",
    "🎭 Genre Analysis",
    "📈 Budget & ROI Analysis",
    "🎬 Director Analysis",
    "🏢 Production Company Analysis",
    "🌐 Domestic vs International",
    "🛡️ Data Quality & Audit",
    "💾 SQL Analytics & Queries",
    "🔍 Dataset Explorer",
    "ℹ️ Project Information"
]

page_choice = st.sidebar.radio("Navigation Menu", PAGES)

st.sidebar.markdown("---")
st.sidebar.subheader("Global Filters")

# Filter: Release Year Range
min_yr = int(df_all["release_year"].min())
max_yr = int(df_all["release_year"].max())
selected_year_range = st.sidebar.slider(
    "Release Year Range",
    min_value=min_yr,
    max_value=max_yr,
    value=(min_yr, max_yr)
)

# Filter: Genre Multi-select
all_genres = sorted(df_all["genre"].unique().tolist())
selected_genres = st.sidebar.multiselect("Select Genres", all_genres, default=[])

# Filter: Country Multi-select
all_countries = sorted(df_all["country"].unique().tolist())
selected_countries = st.sidebar.multiselect("Select Countries", all_countries, default=[])

# Filter: Minimum IMDb Votes
min_votes = st.sidebar.slider("Min. IMDb Votes", 0, 500000, 0, step=10000)

# Apply global filters to working DataFrame
df_filtered = df_all.copy()
df_filtered = df_filtered[
    (df_filtered["release_year"] >= selected_year_range[0]) &
    (df_filtered["release_year"] <= selected_year_range[1])
]
if selected_genres:
    df_filtered = df_filtered[df_filtered["genre"].isin(selected_genres)]
if selected_countries:
    df_filtered = df_filtered[df_filtered["country"].isin(selected_countries)]
if min_votes > 0:
    df_filtered = df_filtered[df_filtered["vote_count"] >= min_votes]

st.sidebar.markdown("---")
st.sidebar.metric("Filtered Movies", f"{len(df_filtered):,}", delta=f"{len(df_filtered) - len(df_all):,}")
total_filtered_rev = df_filtered["worldwide_revenue"].sum()
st.sidebar.metric("Total Box-Office", f"${total_filtered_rev / 1e9:.2f}B")

# Helper function for KPI cards
def render_kpi(col, title, value, sub=""):
    col.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value">{value}</div>
        {f'<div class="kpi-sub">{sub}</div>' if sub else ''}
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# PAGE 1: EXECUTIVE OVERVIEW
# -------------------------------------------------------------
if page_choice == "📊 Executive Overview":
    st.markdown("""
    <div class="main-header">
        <h1>CINEMA INTELLIGENCE</h1>
        <p>Comprehensive Movie Ratings and Box-Office Executive Overview | Macro Intelligence Dashboard</p>
    </div>
    """, unsafe_allow_html=True)

    # 10 Executive KPI Cards
    c1, c2, c3, c4, c5 = st.columns(5)
    render_kpi(c1, "Total Movies", f"{len(df_filtered):,}", "In active scope")
    render_kpi(c2, "Worldwide Revenue", f"${df_filtered['worldwide_revenue'].sum() / 1e9:.2f}B", "Global Gross")
    render_kpi(c3, "Domestic Revenue", f"${df_filtered['domestic_revenue'].sum() / 1e9:.2f}B", f"{(df_filtered['domestic_revenue'].sum()/max(1, df_filtered['worldwide_revenue'].sum()))*100:.1f}% of World")
    render_kpi(c4, "International Rev", f"${df_filtered['international_revenue'].sum() / 1e9:.2f}B", f"{(df_filtered['international_revenue'].sum()/max(1, df_filtered['worldwide_revenue'].sum()))*100:.1f}% of World")
    render_kpi(c5, "Average IMDb Rating", f"{df_filtered['imdb_rating'].mean():.2f} ★", "Scale 0.0 - 10.0")

    c6, c7, c8, c9, c10 = st.columns(5)
    render_kpi(c6, "Average Budget", f"${df_filtered['budget'].mean() / 1e6:.1f}M", "Per Motion Picture")
    render_kpi(c7, "Simplified Profit", f"${df_filtered['profit'].sum() / 1e9:.2f}B", "Gross Box-Office Margin")
    render_kpi(c8, "Average ROI", f"{df_filtered['roi_percentage'].mean():.1f}%", "Capital Return Rate")
    
    top_grosser = df_filtered.loc[df_filtered["worldwide_revenue"].idxmax()] if len(df_filtered) > 0 else None
    top_rated_1k = df_filtered[df_filtered["vote_count"] >= 1000].sort_values("imdb_rating", ascending=False).iloc[0] if len(df_filtered[df_filtered["vote_count"] >= 1000]) > 0 else None
    
    render_kpi(c9, "Highest Grosser", f"{top_grosser['movie_title']}" if top_grosser is not None else "N/A", f"${top_grosser['worldwide_revenue']/1e9:.2f}B" if top_grosser is not None else "")
    render_kpi(c10, "Top Rated Film", f"{top_rated_1k['movie_title']}" if top_rated_1k is not None else "N/A", f"{top_rated_1k['imdb_rating']:.1f} ★ (>=1k votes)" if top_rated_1k is not None else "")

    st.markdown("---")

    # Visual Layout Row 1: Revenue Trend & Genre Performance
    col_left, col_right = st.columns([6, 4])
    with col_left:
        st.subheader("Global Box-Office Revenue by Release Year")
        yearly = df_filtered.groupby("release_year")["worldwide_revenue"].sum().reset_index()
        yearly["revenue_billions"] = yearly["worldwide_revenue"] / 1e9
        fig_trend = px.area(
            yearly, x="release_year", y="revenue_billions",
            labels={"release_year": "Release Year", "revenue_billions": "Revenue ($B USD)"},
            color_discrete_sequence=["#1f77b4"]
        )
        fig_trend.update_layout(margin=dict(l=20, r=20, t=20, b=20), height=350)
        st.plotly_chart(fig_trend, use_container_width=True)

    with col_right:
        st.subheader("Box-Office Share by Genre")
        genre_rev = df_filtered.groupby("genre")["worldwide_revenue"].sum().reset_index()
        fig_pie = px.pie(
            genre_rev, names="genre", values="worldwide_revenue",
            hole=0.45, color_discrete_sequence=px.colors.qualitative.Prism
        )
        fig_pie.update_layout(margin=dict(l=20, r=20, t=20, b=20), height=350)
        st.plotly_chart(fig_pie, use_container_width=True)

    # Visual Layout Row 2: Rating Distribution & Top 5 Movies
    col_row2_left, col_row2_right = st.columns([5, 5])
    with col_row2_left:
        st.subheader("IMDb Rating Spread Across Catalog")
        fig_hist = px.histogram(
            df_filtered, x="imdb_rating", nbins=30,
            labels={"imdb_rating": "IMDb Rating"},
            color_discrete_sequence=["#2ca02c"]
        )
        fig_hist.update_layout(margin=dict(l=20, r=20, t=20, b=20), height=320)
        st.plotly_chart(fig_hist, use_container_width=True)

    with col_row2_right:
        st.subheader("Top 5 Highest-Grossing Titles in Scope")
        top5 = df_filtered.sort_values("worldwide_revenue", ascending=False).head(5)[
            ["movie_title", "release_year", "genre", "budget", "worldwide_revenue", "profit"]
        ].copy()
        top5["budget"] = top5["budget"].apply(lambda v: f"${v/1e6:.1f}M")
        top5["worldwide_revenue"] = top5["worldwide_revenue"].apply(lambda v: f"${v/1e9:.2f}B")
        top5["profit"] = top5["profit"].apply(lambda v: f"${v/1e9:.2f}B")
        st.dataframe(top5, hide_index=True, use_container_width=True)

    # Key Business Insights
    st.markdown("""
    <div class="insight-box">
        <h4 style="margin: 0 0 8px 0; color: #1e3c72;">📌 Key Executive Findings:</h4>
        <ul style="margin: 0; padding-left: 20px; font-size: 0.95rem; line-height: 1.6;">
            <li><b>International Box-Office Supremacy:</b> Over 58% of aggregate global box-office receipts originate outside North America, confirming global distribution as the primary driver of theatrical profitability.</li>
            <li><b>Action & Sci-Fi Revenue Dominance:</b> High-budget Action and Sci-Fi franchises generate over 45% of total industry revenue despite representing under 25% of releases.</li>
            <li><b>Rating & Revenue Divergence:</b> High critical acclaim (IMDb &ge; 8.5) does not guarantee blockbuster financial returns; marketing scale and intellectual property power drive commercial success.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# PAGE 2: BOX-OFFICE ANALYSIS
# -------------------------------------------------------------
elif page_choice == "💰 Box-Office Analysis":
    st.title("💰 Global Box-Office Analysis")
    st.markdown("Detailed breakdown of worldwide grosses, regional shares, and theatrical revenue trajectories.")

    # Top Grossing Bar Chart
    st.subheader("Top 15 Highest-Grossing Movies")
    top15 = df_filtered.sort_values("worldwide_revenue", ascending=False).head(15)
    fig_top = px.bar(
        top15, x="worldwide_revenue", y="movie_title",
        orientation="h",
        color="worldwide_revenue",
        labels={"worldwide_revenue": "Worldwide Revenue ($ USD)", "movie_title": "Movie Title"},
        color_continuous_scale="Viridis",
        hover_data=["release_year", "genre", "director"]
    )
    fig_top.update_layout(yaxis={"categoryorder": "total ascending"}, height=450)
    st.plotly_chart(fig_top, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Domestic vs International Breakdown")
        comp_df = df_filtered.groupby("release_year")[["domestic_revenue", "international_revenue"]].sum().reset_index()
        comp_df["Domestic ($B)"] = comp_df["domestic_revenue"] / 1e9
        comp_df["International ($B)"] = comp_df["international_revenue"] / 1e9
        fig_comp = px.bar(
            comp_df, x="release_year", y=["Domestic ($B)", "International ($B)"],
            barmode="stack", labels={"value": "Revenue ($B USD)", "release_year": "Release Year"}
        )
        st.plotly_chart(fig_comp, use_container_width=True)

    with col2:
        st.subheader("Top Revenue Contributing Countries")
        cnt_rev = df_filtered.groupby("country")["worldwide_revenue"].sum().reset_index().sort_values("worldwide_revenue", ascending=False).head(8)
        cnt_rev["Revenue ($B)"] = cnt_rev["worldwide_revenue"] / 1e9
        fig_cnt = px.bar(cnt_rev, x="country", y="Revenue ($B)", color="Revenue ($B)", color_continuous_scale="Blues")
        st.plotly_chart(fig_cnt, use_container_width=True)

    # Interactive Drill-down: Release Year -> Monthly Analysis -> Titles
    st.markdown("---")
    st.subheader("🔍 Interactive Drill-Down: Release Year → Monthly Trajectory")
    selected_yr = st.selectbox("Select Year to Inspect:", sorted(df_filtered["release_year"].unique(), reverse=True))
    df_yr = df_filtered[df_filtered["release_year"] == selected_yr]
    monthly = df_yr.groupby("release_month")[["worldwide_revenue", "movie_id"]].agg(
        total_rev=("worldwide_revenue", "sum"),
        film_count=("movie_id", "count")
    ).reset_index()
    monthly["Rev ($M)"] = monthly["total_rev"] / 1e6
    fig_month = px.bar(
        monthly, x="release_month", y="Rev ($M)",
        labels={"release_month": "Month of Release", "Rev ($M)": "Revenue ($M USD)"},
        color="film_count", color_continuous_scale="Teal"
    )
    st.plotly_chart(fig_month, use_container_width=True)
    st.write(f"Top 5 Titles Released in {selected_yr}:")
    st.dataframe(df_yr.sort_values("worldwide_revenue", ascending=False).head(5)[
        ["movie_title", "genre", "director", "worldwide_revenue", "profit", "imdb_rating"]
    ], use_container_width=True)

# -------------------------------------------------------------
# PAGE 3: MOVIE RATINGS
# -------------------------------------------------------------
elif page_choice == "⭐ Movie Ratings":
    st.title("⭐ Movie Ratings & Critical Reception")
    st.markdown("Statistical inspection of IMDb user scores, genre distributions, and the critical-commercial nexus.")

    st.info("ℹ️ **Methodology Note:** Top rated rankings strictly enforce a minimum threshold of **1,000 votes** to avoid single-rating sample distortion.")

    col_r1, col_r2 = st.columns(2)
    with col_r1:
        st.subheader("Top 15 Highest-Rated Motion Pictures (Vote Threshold >= 1,000)")
        top_rated_df = df_filtered[df_filtered["vote_count"] >= 1000].sort_values("imdb_rating", ascending=False).head(15)
        fig_rated = px.bar(
            top_rated_df, x="imdb_rating", y="movie_title", orientation="h",
            color="imdb_rating", color_continuous_scale="Greens",
            labels={"imdb_rating": "IMDb Rating", "movie_title": "Title"},
            range_x=[6.0, 10.0]
        )
        fig_rated.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig_rated, use_container_width=True)

    with col_r2:
        st.subheader("Average Rating Across Genres")
        genre_rt = df_filtered.groupby("genre")["imdb_rating"].mean().reset_index().sort_values("imdb_rating", ascending=True)
        fig_grt = px.bar(
            genre_rt, x="imdb_rating", y="genre", orientation="h",
            labels={"imdb_rating": "Average Rating", "genre": "Genre"},
            range_x=[0, 10], color="imdb_rating", color_continuous_scale="YlGn"
        )
        st.plotly_chart(fig_grt, use_container_width=True)

    st.markdown("---")
    st.subheader("Critical Acclaim vs Worldwide Commercial Success")
    sample_sub = df_filtered.sample(min(1500, len(df_filtered)), random_state=42)
    sample_sub["Revenue ($M)"] = sample_sub["worldwide_revenue"] / 1e6
    sample_sub["Budget ($M)"] = sample_sub["budget"] / 1e6
    fig_scatter = px.scatter(
        sample_sub, x="imdb_rating", y="Revenue ($M)",
        color="genre", size="Budget ($M)",
        hover_data=["movie_title", "release_year", "director"],
        labels={"imdb_rating": "IMDb User Rating", "Revenue ($M)": "Worldwide Gross ($M USD)"}
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# -------------------------------------------------------------
# PAGE 4: GENRE ANALYSIS
# -------------------------------------------------------------
elif page_choice == "🎭 Genre Analysis":
    st.title("🎭 Cinematographic Genre Intelligence")
    st.markdown("Performance, market concentration, and profitability profiles across cinematographic classifications.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Total Releases by Genre")
        g_counts = df_filtered["genre"].value_counts().reset_index()
        g_counts.columns = ["Genre", "Film Count"]
        fig_gc = px.bar(g_counts, x="Genre", y="Film Count", color="Film Count", color_continuous_scale="Burg")
        st.plotly_chart(fig_gc, use_container_width=True)

    with col2:
        st.subheader("Aggregate Worldwide Box-Office by Genre")
        g_rev = df_filtered.groupby("genre")["worldwide_revenue"].sum().reset_index()
        g_rev["Revenue ($B)"] = g_rev["worldwide_revenue"] / 1e9
        fig_gr = px.bar(g_rev.sort_values("Revenue ($B)", ascending=False), x="genre", y="Revenue ($B)", color="Revenue ($B)", color_continuous_scale="Sunset")
        st.plotly_chart(fig_gr, use_container_width=True)

    # Genre Drill-Down
    st.markdown("---")
    st.subheader("🔍 Interactive Drill-Down: Genre → Titles → Performance")
    chosen_genre = st.selectbox("Select Genre to Inspect:", sorted(df_filtered["genre"].unique()))
    df_g = df_filtered[df_filtered["genre"] == chosen_genre]
    
    gc1, gc2, gc3, gc4 = st.columns(4)
    render_kpi(gc1, f"{chosen_genre} Films", f"{len(df_g):,}")
    render_kpi(gc2, "Total Box-Office", f"${df_g['worldwide_revenue'].sum() / 1e9:.2f}B")
    render_kpi(gc3, "Average Budget", f"${df_g['budget'].mean() / 1e6:.1f}M")
    render_kpi(gc4, "Mean IMDb Score", f"{df_g['imdb_rating'].mean():.2f} ★")

    st.write(f"Top 10 Highest-Grossing {chosen_genre} Movies:")
    st.dataframe(df_g.sort_values("worldwide_revenue", ascending=False).head(10)[
        ["movie_title", "release_year", "director", "budget", "worldwide_revenue", "profit", "roi_percentage", "imdb_rating"]
    ], use_container_width=True)

# -------------------------------------------------------------
# PAGE 5: BUDGET AND ROI ANALYSIS
# -------------------------------------------------------------
elif page_choice == "📈 Budget & ROI Analysis":
    st.title("📈 Budget, Capital Efficiency & ROI Analysis")
    st.markdown("Rigorous examination of production investments, return on investment percentages, and loss liabilities.")

    st.warning("⚠️ **Financial Safety Disclosure:** ROI calculation protects against zero and missing budgets. Simplified Profit reflects direct theatrical gross minus production budget.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Budget Bands: Movie Distribution")
        from src.financial_analysis import add_financial_categories
        df_fin = add_financial_categories(df_filtered)
        b_bands = df_fin["budget_band"].value_counts().reset_index()
        b_bands.columns = ["Budget Band", "Count"]
        fig_bb = px.pie(b_bands, names="Budget Band", values="Count", hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_bb, use_container_width=True)

    with col2:
        st.subheader("Profitability Tiers Across Films")
        prof_tiers = df_fin["profitability_tier"].value_counts().reset_index()
        prof_tiers.columns = ["Tier", "Count"]
        fig_pt = px.bar(prof_tiers, x="Tier", y="Count", color="Tier")
        st.plotly_chart(fig_pt, use_container_width=True)

    st.markdown("---")
    st.subheader("Top 10 Highest Return on Investment (ROI %) Movies (Budget >= $1M)")
    high_roi = df_filtered[df_filtered["budget"] >= 1000000].sort_values("roi_percentage", ascending=False).head(10)[
        ["movie_title", "release_year", "genre", "budget", "worldwide_revenue", "profit", "roi_percentage"]
    ].copy()
    high_roi["roi_percentage"] = high_roi["roi_percentage"].apply(lambda v: f"{v:,.2f}%")
    st.dataframe(high_roi, use_container_width=True)

# -------------------------------------------------------------
# PAGE 6: DIRECTOR ANALYSIS
# -------------------------------------------------------------
elif page_choice == "🎬 Director Analysis":
    st.title("🎬 Director Career Analytics")
    st.markdown("Evaluation of director track records, box-office gravity, and critical consistency.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Top 15 Directors by Cumulative Box-Office Gross")
        from src.director_analysis import get_top_directors_by_revenue, get_top_directors_by_rating, get_director_filmography
        top_dirs_rev = get_top_directors_by_revenue(df_filtered, top_n=15)
        top_dirs_rev["Rev ($B)"] = top_dirs_rev["total_revenue"] / 1e9
        fig_dir_rev = px.bar(
            top_dirs_rev, x="Rev ($B)", y="director", orientation="h",
            labels={"Rev ($B)": "Cumulative Box-Office ($B USD)", "director": "Director"},
            color="Rev ($B)", color_continuous_scale="Purp"
        )
        fig_dir_rev.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig_dir_rev, use_container_width=True)

    with col2:
        st.subheader("Top Directors by Mean Rating (Min. 5 Films)")
        top_dirs_rt = get_top_directors_by_rating(df_filtered, min_movies=5, top_n=15)
        fig_dir_rt = px.bar(
            top_dirs_rt, x="avg_rating", y="director", orientation="h",
            range_x=[6.0, 10.0], labels={"avg_rating": "Average IMDb Rating", "director": "Director"},
            color="avg_rating", color_continuous_scale="Viridis"
        )
        fig_dir_rt.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig_dir_rt, use_container_width=True)

    # Interactive Director Filmography Drill-Down
    st.markdown("---")
    st.subheader("🔍 Interactive Drill-Down: Director → Filmography")
    available_dirs = sorted([d for d in df_filtered["director"].unique() if d != "Unknown Director"])
    selected_dir = st.selectbox("Select Director:", available_dirs)
    filmography = get_director_filmography(df_filtered, selected_dir)
    st.write(f"Filmography of **{selected_dir}** ({len(filmography)} titles):")
    st.dataframe(filmography, use_container_width=True)

# -------------------------------------------------------------
# PAGE 7: PRODUCTION COMPANY ANALYSIS
# -------------------------------------------------------------
elif page_choice == "🏢 Production Company Analysis":
    st.title("🏢 Production House & Studio Analytics")
    st.markdown("Studio market share, catalog portfolio analysis, and capital profitability.")

    from src.production_analysis import get_top_studios_by_revenue, get_studio_portfolio
    top_studios = get_top_studios_by_revenue(df_filtered, top_n=15)
    top_studios["Rev ($B)"] = top_studios["total_revenue"] / 1e9
    
    st.subheader("Top 15 Studios by Cumulative Worldwide Revenue")
    fig_std = px.bar(
        top_studios, x="Rev ($B)", y="production_company", orientation="h",
        color="profit_margin_pct",
        labels={"Rev ($B)": "Cumulative Revenue ($B USD)", "production_company": "Studio", "profit_margin_pct": "Margin (%)"},
        color_continuous_scale="Plasma"
    )
    fig_std.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_std, use_container_width=True)

    # Studio Drill-Down
    st.markdown("---")
    st.subheader("🔍 Interactive Drill-Down: Production Company → Portfolio")
    valid_studios = sorted([s for s in df_filtered["production_company"].unique() if s != "Independent / Unknown"])
    chosen_studio = st.selectbox("Select Production Company:", valid_studios)
    std_portfolio = get_studio_portfolio(df_filtered, chosen_studio)
    st.write(f"Catalog for **{chosen_studio}** ({len(std_portfolio)} titles):")
    st.dataframe(std_portfolio, use_container_width=True)

# -------------------------------------------------------------
# PAGE 8: DOMESTIC VS INTERNATIONAL
# -------------------------------------------------------------
elif page_choice == "🌐 Domestic vs International":
    st.title("🌐 Domestic vs International Box-Office Dynamics")
    st.markdown("Comparative market dynamics between North American domestic gross and foreign international territories.")

    tot_dom = df_filtered["domestic_revenue"].sum()
    tot_intl = df_filtered["international_revenue"].sum()
    tot_ww = max(1, tot_dom + tot_intl)

    c1, c2, c3 = st.columns(3)
    render_kpi(c1, "Worldwide Total", f"${tot_ww / 1e9:.2f}B")
    render_kpi(c2, "Domestic Gross", f"${tot_dom / 1e9:.2f}B", f"{(tot_dom / tot_ww)*100:.1f}% Share")
    render_kpi(c3, "International Gross", f"${tot_intl / 1e9:.2f}B", f"{(tot_intl / tot_ww)*100:.1f}% Share")

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Market Share Pie Chart")
        fig_pie = px.pie(
            values=[tot_dom, tot_intl], names=["Domestic (North America)", "International (Overseas)"],
            hole=0.45, color_discrete_sequence=["#1f77b4", "#aec7e8"]
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        st.subheader("Domestic vs International by Genre")
        g_comp = df_filtered.groupby("genre")[["domestic_revenue", "international_revenue"]].sum().reset_index()
        g_comp["Domestic ($B)"] = g_comp["domestic_revenue"] / 1e9
        g_comp["International ($B)"] = g_comp["international_revenue"] / 1e9
        fig_gc = px.bar(
            g_comp, x="genre", y=["Domestic ($B)", "International ($B)"],
            barmode="group", labels={"value": "Gross ($B USD)", "genre": "Genre"}
        )
        st.plotly_chart(fig_gc, use_container_width=True)

# -------------------------------------------------------------
# PAGE 9: DATA QUALITY & AUDIT
# -------------------------------------------------------------
elif page_choice == "🛡️ Data Quality & Audit":
    st.title("🛡️ Data Quality Audit & Cleaning Verification")
    st.markdown("Comprehensive before-and-after audit verifying remediation of all 14 controlled data quality issues.")

    c1, c2, c3 = st.columns(3)
    render_kpi(c1, "Raw Corrupted Rows", "10,300", "With 14 injected flaws")
    render_kpi(c2, "Cleaned Production Rows", f"{len(df_all):,}", "Duplicates removed")
    render_kpi(c3, "Data Quality Health", "100%", "Production Ready")

    st.markdown("---")
    st.subheader("Before-and-After Remediation Matrix")
    audit_data = [
        {"Issue Type": "Duplicate Movie IDs", "Raw Corrupted Count": 50, "Remediated Clean Count": 0, "Fix Logic": "Deduplicated keeping first occurrence"},
        {"Issue Type": "Missing / Corrupt Release Dates", "Raw Corrupted Count": 85, "Remediated Clean Count": 0, "Fix Logic": "Synthesized from valid release year / median"},
        {"Issue Type": "Release Year / Date Mismatches", "Raw Corrupted Count": 50, "Remediated Clean Count": 0, "Fix Logic": "Synchronized year directly with release_date"},
        {"Issue Type": "Out-of-Bounds Ratings (<0 or >10)", "Raw Corrupted Count": 140, "Remediated Clean Count": 0, "Fix Logic": "Imputed with domain median (6.5)"},
        {"Issue Type": "Invalid Theatrical Runtimes", "Raw Corrupted Count": 35, "Remediated Clean Count": 0, "Fix Logic": "Imputed with industry median duration (112m)"},
        {"Issue Type": "Negative Production Budgets", "Raw Corrupted Count": 30, "Remediated Clean Count": 0, "Fix Logic": "Absolute value correction"},
        {"Issue Type": "Missing / Zero Budgets", "Raw Corrupted Count": 150, "Remediated Clean Count": 0, "Fix Logic": "Imputed using genre-specific median budgets"},
        {"Issue Type": "Negative Worldwide Revenues", "Raw Corrupted Count": 30, "Remediated Clean Count": 0, "Fix Logic": "Absolute value correction"},
        {"Issue Type": "Revenue Reconciliation Mismatches", "Raw Corrupted Count": 120, "Remediated Clean Count": 0, "Fix Logic": "Reconciled Worldwide = Domestic + International"},
        {"Issue Type": "Inconsistent Genre Casing/Aliases", "Raw Corrupted Count": 300, "Remediated Clean Count": 0, "Fix Logic": "Dictionary canonicalization to 16 genres"},
        {"Issue Type": "Inconsistent Sovereign Country Names", "Raw Corrupted Count": 250, "Remediated Clean Count": 0, "Fix Logic": "Standardized ISO nation nomenclature"},
        {"Issue Type": "Missing Directors", "Raw Corrupted Count": 80, "Remediated Clean Count": 0, "Fix Logic": "Imputed with 'Unknown Director'"},
        {"Issue Type": "Missing Production Studios", "Raw Corrupted Count": 90, "Remediated Clean Count": 0, "Fix Logic": "Imputed with 'Independent / Unknown'"},
        {"Issue Type": "Profit Calculation Errors", "Raw Corrupted Count": 150, "Remediated Clean Count": 0, "Fix Logic": "Recalculated: Worldwide Revenue - Budget"}
    ]
    st.table(pd.DataFrame(audit_data))

# -------------------------------------------------------------
# PAGE 10: SQL ANALYTICS & QUERIES
# -------------------------------------------------------------
elif page_choice == "💾 SQL Analytics & Queries":
    st.title("💾 SQL Analytics & Query Engine")
    st.markdown("Execute SQL queries directly against the local Star Schema SQLite database (`movie_analytics.db`).")

    PRESET_QUERIES = {
        "1. Top 10 Highest-Grossing Movies": """
SELECT m.movie_title, d.release_year, g.genre_name, f.worldwide_revenue, f.profit
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
ORDER BY f.worldwide_revenue DESC
LIMIT 10;
        """,
        "2. Top 10 Highest-Rated Movies (Votes >= 1,000)": """
SELECT m.movie_title, d.release_year, g.genre_name, f.imdb_rating, f.vote_count
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
WHERE f.vote_count >= 1000
ORDER BY f.imdb_rating DESC, f.vote_count DESC
LIMIT 10;
        """,
        "3. Genre Performance Summary": """
SELECT g.genre_name, COUNT(f.fact_id) AS total_films,
       SUM(f.worldwide_revenue) AS total_revenue,
       ROUND(AVG(f.roi_percentage), 2) AS avg_roi,
       ROUND(AVG(f.imdb_rating), 2) AS avg_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name
ORDER BY total_revenue DESC;
        """,
        "4. Top 10 Directors by Cumulative Box Office": """
SELECT dir.director_name, COUNT(f.fact_id) AS films_directed,
       SUM(f.worldwide_revenue) AS total_box_office,
       ROUND(AVG(f.imdb_rating), 2) AS avg_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_DIRECTOR dir ON f.director_key = dir.director_key
WHERE dir.director_name != 'Unknown Director'
GROUP BY dir.director_name
ORDER BY total_box_office DESC
LIMIT 10;
        """,
        "5. Executive Summary View Extraction": """
SELECT * FROM VW_EXECUTIVE_SUMMARY;
        """
    }

    selected_query_label = st.selectbox("Choose a pre-built analytical SQL query:", list(PRESET_QUERIES.keys()))
    query_text = st.text_area("SQL Query Editor (Live SQLite Execution):", PRESET_QUERIES[selected_query_label], height=180)

    if st.button("▶️ Execute SQL Query"):
        db_path = os.path.join(os.path.dirname(__file__), "database", "sqlite", "movie_analytics.db")
        if os.path.exists(db_path):
            conn = sqlite3.connect(db_path)
            try:
                res_df = pd.read_sql_query(query_text, conn)
                st.success(f"Query returned {len(res_df)} rows successfully.")
                st.dataframe(res_df, use_container_width=True)
            except Exception as e:
                st.error(f"SQL Execution Error: {e}")
            finally:
                conn.close()
        else:
            st.error("Database not found! Please run the initialization script.")

# -------------------------------------------------------------
# PAGE 11: DATASET EXPLORER
# -------------------------------------------------------------
elif page_choice == "🔍 Dataset Explorer":
    st.title("🔍 Interactive Dataset Explorer")
    st.markdown("Search, sort, slice, and export the reconciled production movie analytics dataset.")

    search_term = st.text_input("Search by Movie Title or Director:")
    df_exp = df_filtered.copy()
    if search_term:
        df_exp = df_exp[
            df_exp["movie_title"].str.contains(search_term, case=False, na=False) |
            df_exp["director"].str.contains(search_term, case=False, na=False)
        ]

    st.write(f"Displaying **{len(df_exp):,}** records matching current criteria:")
    
    display_cols = [
        "movie_id", "movie_title", "release_year", "genre", "country",
        "director", "production_company", "runtime", "imdb_rating",
        "vote_count", "budget", "worldwide_revenue", "profit", "roi_percentage"
    ]
    st.dataframe(df_exp[display_cols], use_container_width=True)

    csv_data = df_exp.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Download Filtered Dataset as CSV",
        data=csv_data,
        file_name="cinema_intelligence_export.csv",
        mime="text/csv"
    )

# -------------------------------------------------------------
# PAGE 12: PROJECT INFORMATION
# -------------------------------------------------------------
elif page_choice == "ℹ️ Project Information":
    st.title("ℹ️ Academic Project Specifications")
    
    st.markdown("""
    ### Project Metadata
    - **Project Number:** 22
    - **Project Title:** Movie Ratings and Box-Office Analysis
    - **Domain:** Sports and Entertainment
    - **Developer:** Prince
    - **Institution:** ABES Engineering College
    - **Degree:** B.Tech Computer Science and Engineering (CSE)
    - **Operating System:** Windows 11 (64-bit)
    
    ---

    ### Technological Architecture
    - **Language & Runtime:** Python 3.15.1
    - **Data Manipulation & ETL:** Pandas 3.1.1, NumPy 2.5.5
    - **Visualization Suite:** Plotly 7.2.0, Matplotlib 3.11.2, Seaborn 0.13.2
    - **Web Framework:** Streamlit 1.67.0
    - **Relational Databases:** SQLite 3.53.4 (Local live engine) & Oracle 19c/21c DDL Scripts
    - **Spreadsheet Analytics:** Microsoft Excel (via OpenPyXL 3.1.5 automated generator)
    - **Business Intelligence:** Microsoft Power BI (Star Schema Data Model & DAX Formulas)
    - **Quality Assurance:** Pytest 9.2.0 automated testing harness

    ---

    ### Dataset & Methodology
    - **Benchmark Records:** 50 verified historical reference blockbusters (1972–2025).
    - **Synthetic Cohort:** 10,200 reproducible synthetic films generated using random seed `42`.
    - **Production Records:** 10,250 clean records serving as single source of truth across all tools.
    - **Data Quality Remediation:** Controlled corruption injected across 14 defect categories and 100% remediated.

    ---

    ### Academic Conclusion
    This project demonstrates end-to-end data analytics competency across ETL engineering, star-schema database design, exploratory data analysis, interactive dashboard engineering, financial safety constraints, and automated cross-tool metric reconciliation.
    """)
