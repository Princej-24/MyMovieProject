-- 02_insert_or_load_data.sql
-- Instructions and template for staging data insertion from cleaned_movies.csv

-- In SQLite environment, data is ETL-loaded directly via Python SQLite connector (build_database.py).
-- Below is the standard SQL DML template illustrating relational insertion logic.

-- Example inserting into DIM_GENRE:
-- INSERT OR IGNORE INTO DIM_GENRE (genre_name) VALUES ('Action'), ('Comedy'), ('Drama'), ('Sci-Fi');

-- Example inserting into DIM_COUNTRY:
-- INSERT OR IGNORE INTO DIM_COUNTRY (country_name, original_language) VALUES ('United States', 'en'), ('United Kingdom', 'en');

-- Fact table insert pattern joining dimensions:
/*
INSERT INTO FACT_MOVIE_PERFORMANCE (
    movie_id, movie_key, date_key, genre_key, director_key,
    production_company_key, country_key, budget, domestic_revenue,
    international_revenue, worldwide_revenue, profit, roi_percentage,
    imdb_rating, vote_count
)
SELECT 
    m.movie_id, m.movie_key, d.date_key, g.genre_key, dir.director_key,
    c.production_company_key, cnt.country_key,
    stg.budget, stg.domestic_revenue, stg.international_revenue,
    stg.worldwide_revenue, stg.profit, stg.roi_percentage,
    stg.imdb_rating, stg.vote_count
FROM STAGING_MOVIES stg
JOIN DIM_MOVIE m ON stg.movie_id = m.movie_id
JOIN DIM_DATE d ON CAST(strftime('%Y%m%d', stg.release_date) AS INTEGER) = d.date_key
JOIN DIM_GENRE g ON stg.genre = g.genre_name
JOIN DIM_DIRECTOR dir ON stg.director = dir.director_name
JOIN DIM_PRODUCTION_COMPANY c ON stg.production_company = c.company_name
JOIN DIM_COUNTRY cnt ON stg.country = cnt.country_name;
*/
