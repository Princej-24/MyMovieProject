-- 07_financial_analysis.sql
-- Financial Return and Profitability Queries

-- Top 10 Most Profitable Movies
SELECT 
    m.movie_title,
    d.release_year,
    f.budget,
    f.worldwide_revenue,
    f.profit,
    f.roi_percentage
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
ORDER BY f.profit DESC
LIMIT 10;

-- Top 10 Highest ROI Movies (Minimum budget $1M to filter anomalies)
SELECT 
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.budget,
    f.worldwide_revenue,
    f.profit,
    f.roi_percentage
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
WHERE f.budget >= 1000000
ORDER BY f.roi_percentage DESC
LIMIT 10;

-- Profitability by Budget Band
SELECT 
    CASE 
        WHEN f.budget < 5000000 THEN 'Micro Budget (< $5M)'
        WHEN f.budget < 25000000 THEN 'Low Budget ($5M - $25M)'
        WHEN f.budget < 75000000 THEN 'Medium Budget ($25M - $75M)'
        WHEN f.budget < 150000000 THEN 'High Budget ($75M - $150M)'
        ELSE 'Blockbuster ($150M+)'
    END AS budget_tier,
    COUNT(*) AS total_films,
    SUM(f.budget) AS aggregate_budget,
    SUM(f.worldwide_revenue) AS aggregate_revenue,
    SUM(f.profit) AS aggregate_profit,
    ROUND(AVG(f.roi_percentage), 2) AS mean_roi_pct
FROM FACT_MOVIE_PERFORMANCE f
GROUP BY budget_tier
ORDER BY aggregate_revenue DESC;
