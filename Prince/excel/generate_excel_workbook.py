"""
Excel Workbook Generator for Cinema Intelligence Platform
Creates excel/Movie_Analytics_Dashboard.xlsx with 12 structured, formatted sheets.
"""

import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import pandas as pd
import numpy as np

OUTPUT_EXCEL = os.path.join("excel", "Movie_Analytics_Dashboard.xlsx")

def create_excel_workbook():
    os.makedirs(os.path.dirname(OUTPUT_EXCEL), exist_ok=True)
    
    # Load data
    df_clean = pd.read_csv("data/processed/cleaned_movies.csv")
    df_raw = pd.read_csv("data/raw/raw_movies_with_errors.csv")
    
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    # Styles
    font_title = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
    font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_bold = Font(name="Calibri", size=11, bold=True)
    font_regular = Font(name="Calibri", size=11)
    
    fill_navy = PatternFill(start_color="1E3C72", end_color="1E3C72", fill_type="solid")
    fill_blue_header = PatternFill(start_color="2A5298", end_color="2A5298", fill_type="solid")
    fill_accent = PatternFill(start_color="E9ECEF", end_color="E9ECEF", fill_type="solid")
    fill_kpi = PatternFill(start_color="F0F4F8", end_color="F0F4F8", fill_type="solid")

    thin_border = Border(
        left=Side(style='thin', color='DDDDDD'),
        right=Side(style='thin', color='DDDDDD'),
        top=Side(style='thin', color='DDDDDD'),
        bottom=Side(style='thin', color='DDDDDD')
    )

    def style_table_headers(ws, row_num, num_cols):
        for col in range(1, num_cols + 1):
            cell = ws.cell(row=row_num, column=col)
            cell.font = font_header
            cell.fill = fill_blue_header
            cell.alignment = Alignment(horizontal="center", vertical="center")

    def auto_fit_columns(ws, max_cols=30):
        for col in range(1, min(ws.max_column + 1, max_cols)):
            col_letter = get_column_letter(col)
            max_len = 0
            for row in range(1, min(ws.max_row + 1, 100)):
                val = str(ws.cell(row=row, column=col).value or "")
                if len(val) > max_len:
                    max_len = len(val)
            ws.column_dimensions[col_letter].width = max(max_len + 3, 12)

    # -------------------------------------------------------------
    # 1. Sheet: Dashboard
    # -------------------------------------------------------------
    ws_dash = wb.create_sheet("Dashboard")
    ws_dash.views.sheetView[0].showGridLines = True
    
    # Title Banner
    ws_dash.merge_cells("A1:H2")
    title_cell = ws_dash["A1"]
    title_cell.value = "CINEMA INTELLIGENCE — EXECUTIVE ANALYTICS DASHBOARD"
    title_cell.font = font_title
    title_cell.fill = fill_navy
    title_cell.alignment = Alignment(horizontal="center", vertical="center")

    # Developer Tag
    ws_dash.merge_cells("A3:H3")
    ws_dash["A3"].value = "Developer: Prince | ABES Engineering College | B.Tech CSE | Project No. 22"
    ws_dash["A3"].font = Font(name="Calibri", size=10, italic=True, color="555555")
    ws_dash["A3"].alignment = Alignment(horizontal="center", vertical="center")

    # KPI Block 1
    kpis = [
        ("Total Motion Pictures", f"{len(df_clean):,}", "B5", "B6"),
        ("Worldwide Gross", f"${df_clean['worldwide_revenue'].sum() / 1e9:.2f} Billion", "D5", "D6"),
        ("Simplified Profit", f"${df_clean['profit'].sum() / 1e9:.2f} Billion", "F5", "F6"),
        ("Average Rating", f"{df_clean['imdb_rating'].mean():.2f} / 10.0", "H5", "H6"),
        ("Average Budget", f"${df_clean['budget'].mean() / 1e6:.1f} Million", "B8", "B9"),
        ("Domestic Revenue", f"${df_clean['domestic_revenue'].sum() / 1e9:.2f} Billion", "D8", "D9"),
        ("International Revenue", f"${df_clean['international_revenue'].sum() / 1e9:.2f} Billion", "F8", "F9"),
        ("Average Capital ROI", f"{df_clean['roi_percentage'].mean():.1f}%", "H8", "H9")
    ]
    for label, val, c_title, c_val in kpis:
        ws_dash[c_title] = label
        ws_dash[c_title].font = Font(name="Calibri", size=9, color="777777", bold=True)
        ws_dash[c_title].alignment = Alignment(horizontal="center")
        ws_dash[c_val] = val
        ws_dash[c_val].font = Font(name="Calibri", size=13, bold=True, color="1E3C72")
        ws_dash[c_val].alignment = Alignment(horizontal="center")

    # Top 5 Grossing Table on Dashboard
    ws_dash["B12"] = "Top 5 Highest-Grossing Movies of All Time"
    ws_dash["B12"].font = Font(name="Calibri", size=12, bold=True, color="1E3C72")
    dash_headers = ["Movie Title", "Release Year", "Genre", "Budget ($)", "Worldwide Revenue ($)", "Profit ($)", "Rating"]
    for col_idx, h in enumerate(dash_headers, start=2):
        ws_dash.cell(row=13, column=col_idx, value=h)
    style_table_headers(ws_dash, 13, 8)
    
    top5 = df_clean.sort_values("worldwide_revenue", ascending=False).head(5)
    for r_idx, (_, row) in enumerate(top5.iterrows(), start=14):
        ws_dash.cell(row=r_idx, column=2, value=row["movie_title"])
        ws_dash.cell(row=r_idx, column=3, value=row["release_year"])
        ws_dash.cell(row=r_idx, column=4, value=row["genre"])
        c_b = ws_dash.cell(row=r_idx, column=5, value=row["budget"])
        c_b.number_format = '$#,##0'
        c_w = ws_dash.cell(row=r_idx, column=6, value=row["worldwide_revenue"])
        c_w.number_format = '$#,##0'
        c_p = ws_dash.cell(row=r_idx, column=7, value=row["profit"])
        c_p.number_format = '$#,##0'
        ws_dash.cell(row=r_idx, column=8, value=row["imdb_rating"])

    auto_fit_columns(ws_dash, 10)

    # -------------------------------------------------------------
    # 2. Sheet: Raw_Data
    # -------------------------------------------------------------
    ws_raw = wb.create_sheet("Raw_Data")
    ws_raw.views.sheetView[0].showGridLines = True
    ws_raw.freeze_panes = "A2"
    # Write first 500 rows of raw corrupted data
    raw_sub = df_raw.head(500)
    for col_idx, col_name in enumerate(raw_sub.columns, start=1):
        ws_raw.cell(row=1, column=col_idx, value=col_name)
    style_table_headers(ws_raw, 1, len(raw_sub.columns))
    
    for row_idx, row in enumerate(raw_sub.itertuples(index=False), start=2):
        for col_idx, val in enumerate(row, start=1):
            c = ws_raw.cell(row=row_idx, column=col_idx, value=val if pd.notna(val) else "")
            c.font = font_regular
    auto_fit_columns(ws_raw, 25)

    # -------------------------------------------------------------
    # 3. Sheet: Cleaned_Data
    # -------------------------------------------------------------
    ws_clean = wb.create_sheet("Cleaned_Data")
    ws_clean.views.sheetView[0].showGridLines = True
    ws_clean.freeze_panes = "A2"
    # Write first 1000 cleaned rows
    clean_sub = df_clean.head(1000)
    for col_idx, col_name in enumerate(clean_sub.columns, start=1):
        ws_clean.cell(row=1, column=col_idx, value=col_name)
    style_table_headers(ws_clean, 1, len(clean_sub.columns))

    for row_idx, row in enumerate(clean_sub.itertuples(index=False), start=2):
        for col_idx, val in enumerate(row, start=1):
            c = ws_clean.cell(row=row_idx, column=col_idx, value=val)
            c.font = font_regular
            # Number formatting
            if clean_sub.columns[col_idx-1] in ["budget", "domestic_revenue", "international_revenue", "worldwide_revenue", "profit"]:
                c.number_format = '$#,##0'
            elif clean_sub.columns[col_idx-1] == "roi_percentage":
                c.number_format = '0.00'
            elif clean_sub.columns[col_idx-1] == "imdb_rating":
                c.number_format = '0.0'
    auto_fit_columns(ws_clean, 25)

    # -------------------------------------------------------------
    # 4. Sheet: Data_Dictionary
    # -------------------------------------------------------------
    ws_dict = wb.create_sheet("Data_Dictionary")
    ws_dict.views.sheetView[0].showGridLines = True
    dict_headers = ["Field Name", "Data Type", "Nullable", "Description", "Business Logic / Validation"]
    for col_idx, h in enumerate(dict_headers, start=1):
        ws_dict.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_dict, 1, len(dict_headers))
    
    dict_rows = [
        ("movie_id", "VARCHAR(16)", "NO", "Primary Key identifier", "Alphanumeric unique identifier"),
        ("movie_title", "VARCHAR(255)", "NO", "Official feature title", "Non-empty string"),
        ("release_date", "DATE", "NO", "Premiere date YYYY-MM-DD", "ISO-8601 calendar date"),
        ("release_year", "INTEGER", "NO", "Theatrical release year", "1970 - 2026"),
        ("release_month", "INTEGER", "NO", "Month of premiere (1-12)", "Calendar month"),
        ("genre", "VARCHAR(64)", "NO", "Primary film genre", "Standardized title case (16 genres)"),
        ("original_language", "VARCHAR(8)", "NO", "ISO 639-1 language code", "2-letter lowercase code"),
        ("country", "VARCHAR(64)", "NO", "Production country", "Standardized sovereign country name"),
        ("director", "VARCHAR(128)", "NO", "Credited director", "Defaults to 'Unknown Director'"),
        ("production_company", "VARCHAR(128)", "NO", "Primary studio", "Defaults to 'Independent / Unknown'"),
        ("runtime", "INTEGER", "NO", "Duration in minutes", "Bounded between 40 and 360"),
        ("imdb_rating", "FLOAT", "NO", "Weighted user score (0-10)", "Bounded strictly 0.0 to 10.0"),
        ("vote_count", "BIGINT", "NO", "Total ratings count", "Threshold >= 1,000 for rankings"),
        ("budget", "BIGINT", "NO", "Production budget in USD", "Non-negative integer"),
        ("domestic_revenue", "BIGINT", "NO", "North America gross USD", "Non-negative integer"),
        ("international_revenue", "BIGINT", "NO", "Foreign territories gross", "Non-negative integer"),
        ("worldwide_revenue", "BIGINT", "NO", "Total global gross USD", "Identity: Domestic + International"),
        ("currency", "VARCHAR(4)", "NO", "Standardized currency code", "Fixed standard: USD"),
        ("profit", "BIGINT", "NO", "Simplified gross profit", "Formula: Worldwide - Budget"),
        ("roi_percentage", "FLOAT", "NO", "Return on Investment (%)", "Formula: ((Worldwide - Budget)/Budget)*100"),
        ("popularity", "FLOAT", "NO", "Audience index score", "0.0 - 100.0 score"),
        ("movie_status", "VARCHAR(32)", "NO", "Release status", "Default: Released"),
        ("data_source", "VARCHAR(32)", "NO", "Provenance label", "Public Benchmark vs Synthetic")
    ]
    for r_idx, r in enumerate(dict_rows, start=2):
        for c_idx, val in enumerate(r, start=1):
            ws_dict.cell(row=r_idx, column=c_idx, value=val)
    auto_fit_columns(ws_dict, 6)

    # -------------------------------------------------------------
    # 5. Sheet: Data_Quality
    # -------------------------------------------------------------
    ws_qual = wb.create_sheet("Data_Quality")
    ws_qual.views.sheetView[0].showGridLines = True
    qual_headers = ["Issue ID", "Anomaly Description", "Raw Error Count", "Clean Count", "Remediation Logic & Strategy"]
    for col_idx, h in enumerate(qual_headers, start=1):
        ws_qual.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_qual, 1, len(qual_headers))
    
    qual_rows = [
        ("Q-01", "Duplicate Movie IDs", 50, 0, "Deduplicated keeping earliest primary key instance"),
        ("Q-02", "Missing or Corrupted Release Dates", 85, 0, "Synthesized from valid release year or median fallback"),
        ("Q-03", "Release Year vs Date Inconsistency", 50, 0, "Synchronized release_year strictly with release_date"),
        ("Q-04", "Invalid IMDb Ratings (< 0 or > 10)", 140, 0, "Imputed with domain median score (6.5)"),
        ("Q-05", "Invalid Runtimes (<= 0 or > 360m)", 35, 0, "Imputed with industry median duration (112 mins)"),
        ("Q-06", "Negative Production Budgets", 30, 0, "Applied absolute value mathematical transformation"),
        ("Q-07", "Missing or Zero Budgets", 150, 0, "Imputed with genre-specific median budgets"),
        ("Q-08", "Negative Worldwide Revenues", 30, 0, "Applied absolute value mathematical transformation"),
        ("Q-09", "Revenue Reconciliation Mismatches", 120, 0, "Reconciled Worldwide Revenue = Domestic + International"),
        ("Q-10", "Inconsistent Genre Casing/Aliases", 300, 0, "Normalized to 16 canonical Title Case genres"),
        ("Q-11", "Inconsistent Country Names", 250, 0, "Standardized against ISO sovereign country list"),
        ("Q-12", "Missing Directors", 80, 0, "Imputed with fallback 'Unknown Director'"),
        ("Q-13", "Missing Production Companies", 90, 0, "Imputed with fallback 'Independent / Unknown'"),
        ("Q-14", "Profit Identity Mismatches", 150, 0, "Recalculated: Worldwide Revenue - Budget")
    ]
    for r_idx, r in enumerate(qual_rows, start=2):
        for c_idx, val in enumerate(r, start=1):
            ws_qual.cell(row=r_idx, column=c_idx, value=val)
    auto_fit_columns(ws_qual, 6)

    # -------------------------------------------------------------
    # 6. Sheet: KPI_Summary
    # -------------------------------------------------------------
    ws_kpi = wb.create_sheet("KPI_Summary")
    ws_kpi.views.sheetView[0].showGridLines = True
    ws_kpi.cell(row=1, column=1, value="Metric Name")
    ws_kpi.cell(row=1, column=2, value="Excel Calculated Formula")
    ws_kpi.cell(row=1, column=3, value="Calculated Metric Value")
    style_table_headers(ws_kpi, 1, 3)

    kpi_formulas = [
        ("Total Movies Count", "=COUNTA(Cleaned_Data!A2:A1001)", len(clean_sub)),
        ("Total Worldwide Revenue ($)", "=SUM(Cleaned_Data!Q2:Q1001)", clean_sub["worldwide_revenue"].sum()),
        ("Total Domestic Revenue ($)", "=SUM(Cleaned_Data!O2:O1001)", clean_sub["domestic_revenue"].sum()),
        ("Total International Revenue ($)", "=SUM(Cleaned_Data!P2:P1001)", clean_sub["international_revenue"].sum()),
        ("Total Budget ($)", "=SUM(Cleaned_Data!N2:N1001)", clean_sub["budget"].sum()),
        ("Total Simplified Profit ($)", "=SUM(Cleaned_Data!S2:S1001)", clean_sub["profit"].sum()),
        ("Average IMDb Rating", "=AVERAGE(Cleaned_Data!L2:L1001)", round(clean_sub["imdb_rating"].mean(), 2)),
        ("Average Budget ($)", "=AVERAGE(Cleaned_Data!N2:N1001)", round(clean_sub["budget"].mean())),
        ("Average ROI Percentage (%)", "=AVERAGE(Cleaned_Data!T2:T1001)", round(clean_sub["roi_percentage"].mean(), 2))
    ]
    for r_idx, (m_name, form, val) in enumerate(kpi_formulas, start=2):
        ws_kpi.cell(row=r_idx, column=1, value=m_name)
        ws_kpi.cell(row=r_idx, column=2, value=form)
        c = ws_kpi.cell(row=r_idx, column=3, value=val)
        if "$" in m_name:
            c.number_format = '$#,##0'
        elif "%" in m_name:
            c.number_format = '0.00'
        elif "Rating" in m_name:
            c.number_format = '0.00'
    auto_fit_columns(ws_kpi, 4)

    # -------------------------------------------------------------
    # 7. Sheet: Pivot_Analysis
    # -------------------------------------------------------------
    ws_piv = wb.create_sheet("Pivot_Analysis")
    ws_piv.views.sheetView[0].showGridLines = True
    piv_headers = ["Decade", "Movie Count", "Total Revenue ($)", "Average Budget ($)", "Average Profit ($)", "Mean ROI (%)"]
    for col_idx, h in enumerate(piv_headers, start=1):
        ws_piv.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_piv, 1, len(piv_headers))
    
    df_clean["decade"] = (df_clean["release_year"] // 10 * 10).astype(str) + "s"
    dec_grp = df_clean.groupby("decade").agg(
        cnt=("movie_id", "count"),
        tot_rev=("worldwide_revenue", "sum"),
        avg_bud=("budget", "mean"),
        avg_prof=("profit", "mean"),
        avg_roi=("roi_percentage", "mean")
    ).reset_index().sort_values("decade")
    
    for r_idx, row in enumerate(dec_grp.itertuples(index=False), start=2):
        ws_piv.cell(row=r_idx, column=1, value=row.decade)
        ws_piv.cell(row=r_idx, column=2, value=row.cnt)
        c1 = ws_piv.cell(row=r_idx, column=3, value=row.tot_rev)
        c1.number_format = '$#,##0'
        c2 = ws_piv.cell(row=r_idx, column=4, value=round(row.avg_bud))
        c2.number_format = '$#,##0'
        c3 = ws_piv.cell(row=r_idx, column=5, value=round(row.avg_prof))
        c3.number_format = '$#,##0'
        c4 = ws_piv.cell(row=r_idx, column=6, value=round(row.avg_roi, 2))
        c4.number_format = '0.00'
    auto_fit_columns(ws_piv, 7)

    # -------------------------------------------------------------
    # 8. Sheet: Genre_Analysis
    # -------------------------------------------------------------
    ws_genre = wb.create_sheet("Genre_Analysis")
    ws_genre.views.sheetView[0].showGridLines = True
    g_headers = ["Genre", "Film Count", "Total Revenue ($)", "Average Revenue ($)", "Total Budget ($)", "Total Profit ($)", "Avg ROI (%)", "Avg Rating"]
    for col_idx, h in enumerate(g_headers, start=1):
        ws_genre.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_genre, 1, len(g_headers))
    
    from src.genre_analysis import get_genre_summary
    g_sum = get_genre_summary(df_clean)
    for r_idx, row in enumerate(g_sum.itertuples(index=False), start=2):
        ws_genre.cell(row=r_idx, column=1, value=row.genre)
        ws_genre.cell(row=r_idx, column=2, value=row.total_movies)
        c_r = ws_genre.cell(row=r_idx, column=3, value=row.total_revenue)
        c_r.number_format = '$#,##0'
        c_ar = ws_genre.cell(row=r_idx, column=4, value=row.avg_revenue)
        c_ar.number_format = '$#,##0'
        c_b = ws_genre.cell(row=r_idx, column=5, value=row.total_budget)
        c_b.number_format = '$#,##0'
        c_p = ws_genre.cell(row=r_idx, column=6, value=row.total_profit)
        c_p.number_format = '$#,##0'
        c_roi = ws_genre.cell(row=r_idx, column=7, value=row.avg_roi)
        c_roi.number_format = '0.00'
        c_rt = ws_genre.cell(row=r_idx, column=8, value=row.avg_rating)
        c_rt.number_format = '0.00'
    auto_fit_columns(ws_genre, 9)

    # -------------------------------------------------------------
    # 9. Sheet: Rating_Analysis
    # -------------------------------------------------------------
    ws_rate = wb.create_sheet("Rating_Analysis")
    ws_rate.views.sheetView[0].showGridLines = True
    rate_headers = ["Rating Tier", "Movie Count", "Total Worldwide Revenue ($)", "Average Revenue ($)", "Average Profit ($)"]
    for col_idx, h in enumerate(rate_headers, start=1):
        ws_rate.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_rate, 1, len(rate_headers))
    
    def rate_tier(r):
        if r >= 8.5: return "Exceptional (8.5 - 10.0)"
        elif r >= 7.5: return "Good (7.5 - 8.4)"
        elif r >= 6.0: return "Average (6.0 - 7.4)"
        else: return "Low (< 6.0)"
    df_clean["rate_tier"] = df_clean["imdb_rating"].apply(rate_tier)
    r_grp = df_clean.groupby("rate_tier").agg(
        cnt=("movie_id", "count"),
        tot_rev=("worldwide_revenue", "sum"),
        avg_rev=("worldwide_revenue", "mean"),
        avg_prof=("profit", "mean")
    ).reset_index().sort_values("tot_rev", ascending=False)
    
    for r_idx, row in enumerate(r_grp.itertuples(index=False), start=2):
        ws_rate.cell(row=r_idx, column=1, value=row.rate_tier)
        ws_rate.cell(row=r_idx, column=2, value=row.cnt)
        c1 = ws_rate.cell(row=r_idx, column=3, value=row.tot_rev)
        c1.number_format = '$#,##0'
        c2 = ws_rate.cell(row=r_idx, column=4, value=round(row.avg_rev))
        c2.number_format = '$#,##0'
        c3 = ws_rate.cell(row=r_idx, column=5, value=round(row.avg_prof))
        c3.number_format = '$#,##0'
    auto_fit_columns(ws_rate, 6)

    # -------------------------------------------------------------
    # 10. Sheet: Financial_Analysis
    # -------------------------------------------------------------
    ws_fin = wb.create_sheet("Financial_Analysis")
    ws_fin.views.sheetView[0].showGridLines = True
    fin_headers = ["Budget Band", "Film Count", "Aggregate Budget ($)", "Aggregate Worldwide Revenue ($)", "Aggregate Profit ($)", "Average ROI (%)"]
    for col_idx, h in enumerate(fin_headers, start=1):
        ws_fin.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_fin, 1, len(fin_headers))

    from src.financial_analysis import add_financial_categories
    df_fin_cat = add_financial_categories(df_clean)
    fin_grp = df_fin_cat.groupby("budget_band").agg(
        cnt=("movie_id", "count"),
        tot_bud=("budget", "sum"),
        tot_rev=("worldwide_revenue", "sum"),
        tot_prof=("profit", "sum"),
        avg_roi=("roi_percentage", "mean")
    ).reset_index().sort_values("tot_rev", ascending=False)
    
    for r_idx, row in enumerate(fin_grp.itertuples(index=False), start=2):
        ws_fin.cell(row=r_idx, column=1, value=row.budget_band)
        ws_fin.cell(row=r_idx, column=2, value=row.cnt)
        c1 = ws_fin.cell(row=r_idx, column=3, value=row.tot_bud)
        c1.number_format = '$#,##0'
        c2 = ws_fin.cell(row=r_idx, column=4, value=row.tot_rev)
        c2.number_format = '$#,##0'
        c3 = ws_fin.cell(row=r_idx, column=5, value=row.tot_prof)
        c3.number_format = '$#,##0'
        c4 = ws_fin.cell(row=r_idx, column=6, value=round(row.avg_roi, 2))
        c4.number_format = '0.00'
    auto_fit_columns(ws_fin, 7)

    # -------------------------------------------------------------
    # 11. Sheet: Director_Analysis
    # -------------------------------------------------------------
    ws_dir = wb.create_sheet("Director_Analysis")
    ws_dir.views.sheetView[0].showGridLines = True
    dir_headers = ["Director", "Films Directed", "Cumulative Worldwide Revenue ($)", "Average Revenue ($)", "Total Profit ($)", "Mean Rating", "Mean ROI (%)"]
    for col_idx, h in enumerate(dir_headers, start=1):
        ws_dir.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_dir, 1, len(dir_headers))

    from src.director_analysis import get_top_directors_by_revenue
    top_dirs = get_top_directors_by_revenue(df_clean, top_n=20)
    for r_idx, row in enumerate(top_dirs.itertuples(index=False), start=2):
        ws_dir.cell(row=r_idx, column=1, value=row.director)
        ws_dir.cell(row=r_idx, column=2, value=row.movie_count)
        c1 = ws_dir.cell(row=r_idx, column=3, value=row.total_revenue)
        c1.number_format = '$#,##0'
        c2 = ws_dir.cell(row=r_idx, column=4, value=row.avg_revenue)
        c2.number_format = '$#,##0'
        c3 = ws_dir.cell(row=r_idx, column=5, value=row.total_profit)
        c3.number_format = '$#,##0'
        c4 = ws_dir.cell(row=r_idx, column=6, value=row.avg_rating)
        c4.number_format = '0.00'
        c5 = ws_dir.cell(row=r_idx, column=7, value=row.avg_roi)
        c5.number_format = '0.00'
    auto_fit_columns(ws_dir, 8)

    # -------------------------------------------------------------
    # 12. Sheet: Production_Company_Analysis
    # -------------------------------------------------------------
    ws_prod = wb.create_sheet("Production_Company_Analysis")
    ws_prod.views.sheetView[0].showGridLines = True
    prod_headers = ["Production Company", "Portfolio Size", "Cumulative Revenue ($)", "Cumulative Budget ($)", "Cumulative Profit ($)", "Profit Margin (%)", "Avg ROI (%)", "Avg Rating"]
    for col_idx, h in enumerate(prod_headers, start=1):
        ws_prod.cell(row=1, column=col_idx, value=h)
    style_table_headers(ws_prod, 1, len(prod_headers))

    from src.production_analysis import get_top_studios_by_revenue
    top_studios = get_top_studios_by_revenue(df_clean, top_n=20)
    for r_idx, row in enumerate(top_studios.itertuples(index=False), start=2):
        ws_prod.cell(row=r_idx, column=1, value=row.production_company)
        ws_prod.cell(row=r_idx, column=2, value=row.movie_count)
        c1 = ws_prod.cell(row=r_idx, column=3, value=row.total_revenue)
        c1.number_format = '$#,##0'
        c2 = ws_prod.cell(row=r_idx, column=4, value=row.total_budget)
        c2.number_format = '$#,##0'
        c3 = ws_prod.cell(row=r_idx, column=5, value=row.total_profit)
        c3.number_format = '$#,##0'
        c4 = ws_prod.cell(row=r_idx, column=6, value=row.profit_margin_pct)
        c4.number_format = '0.00'
        c5 = ws_prod.cell(row=r_idx, column=7, value=row.avg_roi)
        c5.number_format = '0.00'
        c6 = ws_prod.cell(row=r_idx, column=8, value=row.avg_rating)
        c6.number_format = '0.00'
    auto_fit_columns(ws_prod, 9)

    # Save workbook
    wb.save(OUTPUT_EXCEL)
    print(f"Excel Workbook successfully generated at {OUTPUT_EXCEL} with {len(wb.sheetnames)} sheets:")
    for name in wb.sheetnames:
        print(f" - {name}")

if __name__ == "__main__":
    create_excel_workbook()
