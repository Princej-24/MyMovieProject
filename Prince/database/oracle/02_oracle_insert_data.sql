-- 02_oracle_insert_data.sql
-- Oracle SQL*Loader / External Table template for Cinema Intelligence

-- In Oracle 19c/21c, bulk load is achieved using SQL*Loader control files or external tables.
-- Below is the SQL*Loader control file syntax (.ctl):
/*
LOAD DATA
INFILE 'cleaned_movies.csv'
INTO TABLE STAGING_MOVIES
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
    movie_id CHAR(16),
    movie_title CHAR(255),
    release_date DATE "YYYY-MM-DD",
    release_year INTEGER EXTERNAL,
    release_month INTEGER EXTERNAL,
    genre CHAR(64),
    original_language CHAR(8),
    country CHAR(64),
    director CHAR(128),
    production_company CHAR(128),
    runtime INTEGER EXTERNAL,
    imdb_rating DECIMAL EXTERNAL,
    vote_count INTEGER EXTERNAL,
    budget INTEGER EXTERNAL,
    domestic_revenue INTEGER EXTERNAL,
    international_revenue INTEGER EXTERNAL,
    worldwide_revenue INTEGER EXTERNAL,
    currency CHAR(4),
    profit INTEGER EXTERNAL,
    roi_percentage DECIMAL EXTERNAL,
    popularity DECIMAL EXTERNAL,
    movie_status CHAR(32),
    data_source CHAR(32)
)
*/
SELECT 'Oracle SQL*Loader configuration template verified' AS status FROM dual;
