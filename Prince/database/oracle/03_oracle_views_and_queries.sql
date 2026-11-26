-- 03_oracle_views_and_queries.sql
-- Oracle 19c/21c Analytical Views and Advanced Analytics

CREATE OR REPLACE VIEW VW_ORA_EXECUTIVE_SUMMARY AS
SELECT 
    COUNT(fact_id) AS total_movies,
    SUM(worldwide_revenue) AS total_worldwide_revenue,
    SUM(domestic_revenue) AS total_domestic_revenue,
    SUM(international_revenue) AS total_international_revenue,
    SUM(budget) AS total_budget,
    SUM(profit) AS total_profit,
    ROUND(AVG(imdb_rating), 2) AS avg_imdb_rating,
    ROUND(AVG(roi_percentage), 2) AS avg_roi_percentage
FROM FACT_MOVIE_PERFORMANCE;

CREATE OR REPLACE VIEW VW_ORA_GENRE_ANALYTICS AS
SELECT 
    g.genre_name,
    COUNT(f.fact_id) AS total_films,
    SUM(f.worldwide_revenue) AS total_worldwide_revenue,
    ROUND(AVG(f.worldwide_revenue), 0) AS avg_revenue,
    SUM(f.profit) AS total_profit,
    ROUND(AVG(f.roi_percentage), 2) AS avg_roi,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name;

-- Top 10 Highest Grossing Movies in Oracle (FETCH FIRST 10 ROWS ONLY syntax)
SELECT 
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.worldwide_revenue,
    f.profit
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
ORDER BY f.worldwide_revenue DESC
FETCH FIRST 10 ROWS ONLY;

-- Top 10 Highest Rated Movies in Oracle (with Vote Threshold >= 1,000)
SELECT 
    m.movie_title,
    d.release_year,
    f.imdb_rating,
    f.vote_count
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
WHERE f.vote_count >= 1000
ORDER BY f.imdb_rating DESC, f.vote_count DESC
FETCH FIRST 10 ROWS ONLY;
