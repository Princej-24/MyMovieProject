-- 03_data_quality_checks.sql
-- Quality Audit and Sanity Queries

-- 1. Check for duplicate movie IDs in fact table
SELECT movie_id, COUNT(*) AS count_occurrences
FROM FACT_MOVIE_PERFORMANCE
GROUP BY movie_id
HAVING COUNT(*) > 1;

-- 2. Check for out-of-bounds IMDb ratings (must be between 0.0 and 10.0)
SELECT COUNT(*) AS invalid_ratings_count
FROM FACT_MOVIE_PERFORMANCE
WHERE imdb_rating < 0.0 OR imdb_rating > 10.0;

-- 3. Check for negative budgets or negative revenues
SELECT COUNT(*) AS negative_financials_count
FROM FACT_MOVIE_PERFORMANCE
WHERE budget < 0 OR domestic_revenue < 0 OR international_revenue < 0 OR worldwide_revenue < 0;

-- 4. Verify Revenue Reconciliation Identity (Worldwide = Domestic + International)
SELECT COUNT(*) AS reconciliation_failures
FROM FACT_MOVIE_PERFORMANCE
WHERE worldwide_revenue != (domestic_revenue + international_revenue);

-- 5. Verify Profit Identity (Profit = Worldwide Revenue - Budget)
SELECT COUNT(*) AS profit_calculation_errors
FROM FACT_MOVIE_PERFORMANCE
WHERE profit != (worldwide_revenue - budget);

-- 6. Check for orphaned foreign keys
SELECT COUNT(*) AS orphaned_records
FROM FACT_MOVIE_PERFORMANCE f
LEFT JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
WHERE m.movie_key IS NULL;
