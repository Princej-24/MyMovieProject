-- 10_views.sql
-- Analytical Materialized / Virtual Views for Business Intelligence

DROP VIEW IF EXISTS VW_EXECUTIVE_SUMMARY;
DROP VIEW IF EXISTS VW_GENRE_PERFORMANCE;
DROP VIEW IF EXISTS VW_DIRECTOR_LEADERBOARD;
DROP VIEW IF EXISTS VW_TOP_RATED_MOVIES;

-- 1. Executive Summary View
CREATE VIEW VW_EXECUTIVE_SUMMARY AS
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

-- 2. Genre Performance View
CREATE VIEW VW_GENRE_PERFORMANCE AS
SELECT 
    g.genre_name,
    COUNT(f.fact_id) AS total_films,
    SUM(f.worldwide_revenue) AS total_worldwide_revenue,
    ROUND(AVG(f.worldwide_revenue), 0) AS avg_revenue,
    SUM(f.budget) AS total_budget,
    SUM(f.profit) AS total_profit,
    ROUND(AVG(f.roi_percentage), 2) AS avg_roi,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name;

-- 3. Director Leaderboard View
CREATE VIEW VW_DIRECTOR_LEADERBOARD AS
SELECT 
    dir.director_name,
    COUNT(f.fact_id) AS total_films,
    SUM(f.worldwide_revenue) AS total_box_office,
    SUM(f.profit) AS total_profit,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_DIRECTOR dir ON f.director_key = dir.director_key
WHERE dir.director_name != 'Unknown Director'
GROUP BY dir.director_name;

-- 4. Top Rated Movies View (Threshold >= 1,000 votes)
CREATE VIEW VW_TOP_RATED_MOVIES AS
SELECT 
    m.movie_id,
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.imdb_rating,
    f.vote_count,
    f.worldwide_revenue
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
WHERE f.vote_count >= 1000
ORDER BY f.imdb_rating DESC, f.vote_count DESC;
