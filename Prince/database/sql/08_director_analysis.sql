-- 08_director_analysis.sql
-- Director Career Performance Queries

-- Top 10 Directors by Cumulative Box-Office Revenue
SELECT 
    dir.director_name,
    COUNT(f.fact_id) AS total_films_directed,
    SUM(f.worldwide_revenue) AS cumulative_worldwide_revenue,
    ROUND(AVG(f.worldwide_revenue), 0) AS avg_revenue_per_film,
    SUM(f.profit) AS total_profit_generated,
    ROUND(AVG(f.imdb_rating), 2) AS mean_imdb_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_DIRECTOR dir ON f.director_key = dir.director_key
WHERE dir.director_name != 'Unknown Director'
GROUP BY dir.director_name
ORDER BY cumulative_worldwide_revenue DESC
LIMIT 10;

-- Top 10 Directors with Highest Average IMDb Rating (Min 5 films)
SELECT 
    dir.director_name,
    COUNT(f.fact_id) AS total_films_directed,
    ROUND(AVG(f.imdb_rating), 2) AS mean_imdb_rating,
    SUM(f.worldwide_revenue) AS total_box_office
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_DIRECTOR dir ON f.director_key = dir.director_key
WHERE dir.director_name != 'Unknown Director'
GROUP BY dir.director_name
HAVING COUNT(f.fact_id) >= 5
ORDER BY mean_imdb_rating DESC
LIMIT 10;
