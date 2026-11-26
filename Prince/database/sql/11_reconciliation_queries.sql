-- 11_reconciliation_queries.sql
-- Cross-Tool Macro Metric Extraction Queries
-- These values serve as the definitive benchmark for cross-tool reconciliation.

-- 1. Macro KPI Reconciliation Block
SELECT 
    'Total Movies' AS metric,
    CAST(COUNT(*) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Total Worldwide Revenue' AS metric,
    CAST(SUM(worldwide_revenue) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Total Domestic Revenue' AS metric,
    CAST(SUM(domestic_revenue) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Total International Revenue' AS metric,
    CAST(SUM(international_revenue) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Total Budget' AS metric,
    CAST(SUM(budget) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Total Simplified Profit' AS metric,
    CAST(SUM(profit) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Average IMDb Rating' AS metric,
    CAST(ROUND(AVG(imdb_rating), 2) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE
UNION ALL
SELECT 
    'Average ROI Percentage' AS metric,
    CAST(ROUND(AVG(roi_percentage), 2) AS TEXT) AS metric_value
FROM FACT_MOVIE_PERFORMANCE;
