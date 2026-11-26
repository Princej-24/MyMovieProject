-- 06_genre_analysis.sql
-- Genre Performance & Profitability Analysis

-- Total & Average Revenue, Budget, and Profit by Genre
SELECT 
    g.genre_name,
    COUNT(*) AS movie_count,
    SUM(f.worldwide_revenue) AS total_worldwide_revenue,
    ROUND(AVG(f.worldwide_revenue), 0) AS avg_revenue,
    SUM(f.budget) AS total_budget,
    ROUND(AVG(f.budget), 0) AS avg_budget,
    SUM(f.profit) AS total_profit,
    ROUND(AVG(f.roi_percentage), 2) AS avg_roi_percentage,
    ROUND(AVG(f.imdb_rating), 2) AS avg_imdb_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name
ORDER BY total_worldwide_revenue DESC;

-- Genre Market Share of Global Box-Office
SELECT 
    g.genre_name,
    SUM(f.worldwide_revenue) AS genre_revenue,
    ROUND(SUM(f.worldwide_revenue) * 100.0 / (SELECT SUM(worldwide_revenue) FROM FACT_MOVIE_PERFORMANCE), 2) AS market_share_percentage
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name
ORDER BY genre_revenue DESC;
