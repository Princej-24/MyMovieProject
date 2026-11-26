# Automated Testing & Quality Assurance Report

**Project:** Movie Ratings and Box-Office Analysis (Project No. 22)  
**Harness:** Pytest 9.2.0 | Python 3.15.1 | Windows 11  
**Developer:** Prince | ABES Engineering College | B.Tech CSE  

---

## 1. Test Suite Summary

- **Total Test Cases Executed:** 18
- **Passed:** 18 (100%)
- **Failed:** 0 (0%)
- **Duration:** 2.19 seconds
- **Result:** **PASSED / PRODUCTION READY**

---

## 2. Test Execution Breakdown

| Test ID | Test Function | Target Module | Scope & Validation Condition | Result |
|---|---|---|---|---|
| **TC-01** | `test_missing_budget_remediation` | `src/data_cleaning.py` | Verified missing budgets are imputed with valid genre medians | **PASSED** |
| **TC-02** | `test_missing_rating_remediation` | `src/data_cleaning.py` | Verified missing ratings are imputed with domain median (6.5) | **PASSED** |
| **TC-03** | `test_duplicate_movie_id_removal` | `src/data_cleaning.py` | Verified duplicate primary keys are purged, preserving first row | **PASSED** |
| **TC-04** | `test_rating_below_zero` | `src/data_cleaning.py` | Verified negative ratings are bounded into $[0.0, 10.0]$ | **PASSED** |
| **TC-05** | `test_rating_above_ten` | `src/data_cleaning.py` | Verified ratings $> 10$ are bounded into $[0.0, 10.0]$ | **PASSED** |
| **TC-06** | `test_negative_budget_correction` | `src/data_cleaning.py` | Verified negative budgets are converted to absolute values | **PASSED** |
| **TC-07** | `test_negative_revenue_correction` | `src/data_cleaning.py` | Verified negative revenues are converted to absolute values | **PASSED** |
| **TC-08** | `test_invalid_release_date` | `src/data_cleaning.py` | Verified unparseable date strings are reconstructed | **PASSED** |
| **TC-09** | `test_invalid_runtime` | `src/data_cleaning.py` | Verified runtimes $\le 0$ or $> 360$ are normalized | **PASSED** |
| **TC-10** | `test_missing_genre` | `src/data_cleaning.py` | Verified missing genres are imputed to canonical defaults | **PASSED** |
| **TC-11** | `test_zero_budget_roi_calculation` | `src/financial_analysis.py` | Verified zero-division is protected when budget is zero/null | **PASSED** |
| **TC-12** | `test_revenue_reconciliation` | `src/data_cleaning.py` | Verified $\text{Worldwide} = \text{Domestic} + \text{International}$ | **PASSED** |
| **TC-13** | `test_empty_dataset_handling` | `src/data_cleaning.py` | Verified pipeline handles zero-length dataframes gracefully | **PASSED** |
| **TC-14** | `test_vote_threshold_for_highest_rated`| `src/data_validation.py` | Verified vote threshold ($\ge 1,000$) is enforced | **PASSED** |
| **TC-15** | `test_genre_revenue_aggregation` | `src/genre_analysis.py` | Verified sum of genre revenues equals total worldwide revenue | **PASSED** |
| **TC-16** | `test_director_revenue_aggregation` | `src/director_analysis.py` | Verified top director aggregates compute non-negative gross | **PASSED** |
| **TC-17** | `test_production_company_aggregation` | `src/production_analysis.py` | Verified studio aggregates compute non-negative gross | **PASSED** |
| **TC-18** | `test_cross_tool_metric_reconciliation` | `tests/test_reconciliation.py`| Verified exact match across Python, SQL database, and Excel | **PASSED** |
