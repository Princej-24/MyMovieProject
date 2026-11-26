# Data Cleaning & Transformation Report

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  
**Date:** Academic Session 2025–2026  
**Module:** `src/data_cleaning.py` & `src/data_validation.py`  

---

## 1. Executive Summary

This report documents the rigorous data cleaning, validation, and reconciliation pipeline executed on the movie dataset. A raw corrupted dataset consisting of **10,300 records** containing **14 controlled data quality anomalies** was subjected to automated remediation. Following the pipeline execution, **10,250 production-ready records** were generated with a **100% data validity score** across all schema and mathematical boundaries.

---

## 2. Before-and-After Metrics

| Quality Dimension | Raw (Corrupted) Dataset | Cleaned Production Dataset | Remediation Strategy |
|---|---|---|---|
| **Total Record Count** | 10,300 | 10,250 | 50 duplicate records purged |
| **Duplicate Primary Keys (`movie_id`)** | 50 | 0 | Deduplicated retaining earliest occurrence |
| **Missing / Invalid Release Dates** | 85 | 0 | Synthesized from verified release year or imputed |
| **Release Year Mismatches** | 50 | 0 | Synchronized directly with validated `release_date` |
| **Invalid Ratings (< 0 or > 10, NaNs)** | 140 | 0 | Imputed with domain median (6.5) |
| **Invalid Runtime Values ($\le 0$ or > 360)**| 35 | 0 | Imputed with industry median duration (112 mins) |
| **Negative Budgets** | 30 | 0 | Converted via absolute value transformation |
| **Missing / Zero Budgets** | 150 | 0 | Imputed using genre-specific median budgets |
| **Negative Worldwide Revenues** | 30 | 0 | Absolute value correction applied |
| **Revenue Reconciliation Discrepancies** | 120 | 0 | Reconciled: $\text{Worldwide} = \text{Domestic} + \text{International}$ |
| **Inconsistent Genre Casing/Aliases** | 300 | 0 | Standardized against 16 canonical Title Case genres |
| **Inconsistent Country Names** | 250 | 0 | Standardized against ISO sovereign nation titles |
| **Missing Directors** | 80 | 0 | Imputed with `"Unknown Director"` fallback |
| **Missing Production Companies** | 90 | 0 | Imputed with `"Independent / Unknown"` fallback |
| **Profit Calculation Inaccuracies** | 150 | 0 | Recalculated: $\text{Worldwide} - \text{Budget}$ |
| **Zero-Budget Division Errors in ROI** | Guarded | 0 | Safe formula implemented; zero-division prevented |

---

## 3. Detailed Remediation Procedures

### 3.1 Primary Key Integrity
- **Issue:** 50 records shared duplicated `movie_id` keys, risking database primary key constraint violations and distorted aggregations.
- **Resolution:** Applied `drop_duplicates(subset=['movie_id'], keep='first')`.

### 3.2 Chronological Reconciliation
- **Issue:** Several raw rows had corrupted strings like `"2015/13/45"` or release years (e.g. `2099`) diverging from theatrical release dates.
- **Resolution:** Parsed all dates using ISO-8601 validation regex. Where invalid, reconstructed valid date anchors from legitimate release years or imputed canonical mid-year dates (`YYYY-06-15`), then synchronized `release_year` and `release_month`.

### 3.3 Text Normalization & Categorical Unification
- **Issue:** Categorical values suffered from fragmented casing (e.g., `'sci-fi'`, `'Sci Fi'`, `'scifi'`, `'action'`, `'USA'`, `'united states'`).
- **Resolution:** Implemented `GENRE_MAP` and `COUNTRY_MAP` dictionary-driven canonicalization ensuring 100% categorical coherence.

### 3.4 Financial Reconciliation & Safety
- **Issue:** Negative currency figures, missing production costs, and divergence between worldwide revenue and the sum of domestic and international markets.
- **Resolution:**
  - Enforced non-negativity across all currency attributes.
  - Imputed unrecorded budgets using genre-specific medians rather than crude zeros, preventing skewed ROI statistics.
  - Re-anchored worldwide revenue to the strict identity:
    $$\text{Worldwide Revenue} = \text{Domestic Revenue} + \text{International Revenue}$$
  - Guarded ROI computation:
    $$\text{ROI} (\%) = \left(\frac{\text{Profit}}{\text{Budget}}\right) \times 100 \quad \text{for } \text{Budget} > 0$$

---

## 4. Quality Audit Verification

The output was verified by running `src/data_validation.py`:
- `total_detected_anomalies`: **0**
- `is_production_ready`: **True**
- Resulting clean datasets saved to:
  - `data/processed/cleaned_movies.csv`
  - `data/processed/movie_analytics.csv`
