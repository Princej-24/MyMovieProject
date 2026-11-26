-- 05_rating_analysis.sql
-- IMDb Rating Analytical Queries

-- Top 10 Highest-Rated Movies (With 1,000 vote count threshold enforced)
SELECT 
    m.movie_title,
    d.release_year,
    g.genre_name,
    f.imdb_rating,
    f.vote_count
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_MOVIE m ON f.movie_key = m.movie_key
JOIN DIM_DATE d ON f.date_key = d.date_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
WHERE f.vote_count >= 1000
ORDER BY f.imdb_rating DESC, f.vote_count DESC
LIMIT 10;

-- Average Ratings by Genre
SELECT 
    g.genre_name,
    COUNT(*) AS total_movies,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating,
    MIN(f.imdb_rating) AS min_rating,
    MAX(f.imdb_rating) AS max_rating
FROM FACT_MOVIE_PERFORMANCE f
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
GROUP BY g.genre_name
ORDER BY avg_rating DESC;

-- Rating vs Box-Office Revenue Correlation Buckets
SELECT 
    CASE 
        WHEN f.imdb_rating >= 8.5 THEN 'Exceptional (8.5 - 10.0)'
        WHEN f.imdb_rating >= 7.5 THEN 'Good (7.5 - 8.4)'
        WHEN f.imdb_rating >= 6.0 THEN 'Average (6.0 - 7.4)'
        ELSE 'Low (< 6.0)'
    END AS rating_tier,
    COUNT(*) AS movie_count,
    ROUND(AVG(f.worldwide_revenue), 0) AS avg_worldwide_revenue,
    ROUND(AVG(f.profit), 0) AS avg_profit
FROM FACT_MOVIE_PERFORMANCE f
GROUP BY rating_tier
ORDER BY avg_worldwide_revenue DESC;
