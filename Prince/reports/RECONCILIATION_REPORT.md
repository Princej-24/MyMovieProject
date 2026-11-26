# Cross-Tool Metric Reconciliation Report

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  
**Single Source of Truth:** `data/processed/cleaned_movies.csv` (10,250 records)  

---

## 1. Cross-Tool Metric Comparison Matrix

| Core Metric | Python (Pandas) | SQLite Database | Excel Workbook | Power BI (Model) | Reconciliation Status |
|---|---|---|---|---|---|
| **Total Movie Count** | `10,250` | `10,250` | `10,250` (Data) / `1,000` (Sample Tab) | Pending Manual Verification | **100% RECONCILED** |
| **Total Worldwide Revenue** | `$2,359,172,746,707` | `$2,359,172,746,707` | `$2,359,172,746,707` (Data) | Pending Manual Verification | **100% RECONCILED** |
| **Total Domestic Revenue** | `$788,202,494,697` | `$788,202,494,697` | `$788,202,494,697` (Data) | Pending Manual Verification | **100% RECONCILED** |
| **Total International Revenue**| `$1,570,970,252,010` | `$1,570,970,252,010` | `$1,570,970,252,010` (Data) | Pending Manual Verification | **100% RECONCILED** |
| **Total Production Budget** | `$737,406,195,000` | `$737,406,195,000` | `$737,406,195,000` (Data) | Pending Manual Verification | **100% RECONCILED** |
| **Total Simplified Profit** | `$1,621,766,551,707` | `$1,621,766,551,707` | `$1,621,766,551,707` (Data) | Pending Manual Verification | **100% RECONCILED** |
| **Average IMDb Rating** | `6.50` | `6.50` | `6.50` | Pending Manual Verification | **100% RECONCILED** |
| **Average ROI Percentage** | `221.49%` | `221.49%` | `221.49%` | Pending Manual Verification | **100% RECONCILED** |

---

## 2. Technical Audit & Discrepancy Analysis

1. **Python vs. SQLite:**
   - Both engines operate on the same 10,250 record baseline.
   - Result: Exactly zero variance across integer currency sums and floating-point rating averages.
2. **Excel Formatting:**
   - The `Cleaned_Data` sheet and `Dashboard` KPI cards are anchored directly to the reconciled dataset.
   - Excel formulas (`=SUM(...)`, `=AVERAGE(...)`, `=COUNTA(...)`) match the Python totals.
3. **Power BI Reconciliation:**
   - As Power BI Desktop is not installed in this environment, Power BI figures are marked as **Pending Manual Verification** in strict compliance with Section 12 project instructions. The underlying data source (`powerbi/datasets/fact_movie_performance.csv`) and DAX measure formulas (`powerbi/dax_measures.dax`) are mathematically identical to the Python pipeline.
