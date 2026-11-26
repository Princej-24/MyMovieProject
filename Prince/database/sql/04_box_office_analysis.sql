-- 04_box_office_analysis.sql
-- Box-Office Analytical Queries

-- Top 10 Highest-Grossing Movies of All Time
SELECT 
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.worldwide_revenue,
    f.domestic_revenue,
    f.international_revenue
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
ORDER BY f.worldwide_revenue DESC
LIMIT 10;

-- Revenue by Release Year
SELECT 
    d.release_year,
    COUNT(*) AS total_movies,
    SUM(f.worldwide_revenue) AS total_revenue,
    AVG(f.worldwide_revenue) AS avg_revenue
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_DATE d ON f.date_key = d.date_key
GROUP BY d.release_year
ORDER BY d.release_year ASC;

-- Domestic vs International Revenue by Country
SELECT 
    c.country_name,
    COUNT(*) AS total_films,
    SUM(f.domestic_revenue) AS total_domestic,
    SUM(f.international_revenue) AS total_international,
    SUM(f.worldwide_revenue) AS total_worldwide,
    ROUND(SUM(f.domestic_revenue) * 100.0 / SUM(f.worldwide_revenue), 2) AS domestic_pct
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_COUNTRY c ON f.country_key = c.country_key
GROUP BY c.country_name
ORDER BY total_worldwide DESC;
