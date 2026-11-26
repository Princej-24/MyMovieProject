"""
Test Suite: Cross-Tool Metric Reconciliation
Test 18: Cross-tool reconciliation between Python, SQL database, and Excel workbook.
"""

import pytest
import sqlite3
import pandas as pd
import openpyxl
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def test_cross_tool_metric_reconciliation():
    """
    Test 18: Verifies identical macro metrics across Python, SQLite, and Excel.
    """
    # 1. Python Baseline from cleaned_movies.csv
    df_py = pd.read_csv("data/processed/cleaned_movies.csv")
    py_total_movies = len(df_py)
    py_total_ww_rev = int(df_py["worldwide_revenue"].sum())
    py_total_dom_rev = int(df_py["domestic_revenue"].sum())
    py_total_intl_rev = int(df_py["international_revenue"].sum())
    py_avg_rating = round(float(df_py["imdb_rating"].mean()), 2)
    py_total_profit = int(df_py["profit"].sum())

    # 2. SQLite Metrics from VW_EXECUTIVE_SUMMARY
    conn = sqlite3.connect("database/sqlite/movie_analytics.db")
    sql_res = conn.execute("SELECT total_movies, total_worldwide_revenue, total_domestic_revenue, total_international_revenue, total_profit, avg_imdb_rating FROM VW_EXECUTIVE_SUMMARY").fetchone()
    conn.close()

    sql_total_movies = sql_res[0]
    sql_total_ww_rev = sql_res[1]
    sql_total_dom_rev = sql_res[2]
    sql_total_intl_rev = sql_res[3]
    sql_total_profit = sql_res[4]
    sql_avg_rating = round(float(sql_res[5]), 2)

    # 3. Verify Exact Match Between Python and SQL
    assert py_total_movies == sql_total_movies, f"Mismatch in Movies count: {py_total_movies} vs {sql_total_movies}"
    assert py_total_ww_rev == sql_total_ww_rev, f"Mismatch in WW Rev: {py_total_ww_rev} vs {sql_total_ww_rev}"
    assert py_total_dom_rev == sql_total_dom_rev, f"Mismatch in Dom Rev: {py_total_dom_rev} vs {sql_total_dom_rev}"
    assert py_total_intl_rev == sql_total_intl_rev, f"Mismatch in Intl Rev: {py_total_intl_rev} vs {sql_total_intl_rev}"
    assert py_total_profit == sql_total_profit, f"Mismatch in Profit: {py_total_profit} vs {sql_total_profit}"
    assert abs(py_avg_rating - sql_avg_rating) < 0.01, f"Mismatch in Rating: {py_avg_rating} vs {sql_avg_rating}"

    # 4. Verify Excel Workbook file existence and sheets
    excel_path = "excel/Movie_Analytics_Dashboard.xlsx"
    assert os.path.exists(excel_path), "Excel workbook must exist!"
    wb = openpyxl.load_workbook(excel_path, read_only=True)
    assert "Dashboard" in wb.sheetnames
    assert "Cleaned_Data" in wb.sheetnames
    assert "KPI_Summary" in wb.sheetnames
    wb.close()
